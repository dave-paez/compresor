#!/usr/bin/env python3
import zipfile
import os
import argparse
import sys

def compress_file_or_folder(source_path, output_zip):
    """Compress a file or folder into a zip archive."""
    if not os.path.exists(source_path):
        print(f"Error: Source '{source_path}' does not exist.")
        sys.exit(1)
    
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        if os.path.isdir(source_path):
            # Walk the directory
            for root, dirs, files in os.walk(source_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    # Create relative path for the archive
                    arcname = os.path.relpath(file_path, start=os.path.dirname(source_path))
                    zipf.write(file_path, arcname)
        else:
            # Single file
            arcname = os.path.basename(source_path)
            zipf.write(source_path, arcname)
    print(f"Compressed '{source_path}' into '{output_zip}'.")

def extract_zip(zip_path, extract_to):
    """Extract a zip archive to a directory."""
    if not os.path.exists(zip_path):
        print(f"Error: Zip file '{zip_path}' does not exist.")
        sys.exit(1)
    
    if not os.path.exists(extract_to):
        os.makedirs(extract_to)
    
    with zipfile.ZipFile(zip_path, 'r') as zipf:
        zipf.extractall(extract_to)
    print(f"Extracted '{zip_path}' into '{extract_to}'.")

def main():
    parser = argparse.ArgumentParser(description="Basic file compressor/decompressor using zip.")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # compress command
    compress_parser = subparsers.add_parser('compress', help='Compress a file or folder')
    compress_parser.add_argument('source', help='File or folder to compress')
    compress_parser.add_argument('-o', '--output', help='Output zip file (default: source.zip)', 
                                 default=None)
    
    # extract command
    extract_parser = subparsers.add_parser('extract', help='Extract a zip archive')
    extract_parser.add_argument('zipfile', help='Zip file to extract')
    extract_parser.add_argument('-d', '--destination', help=' Extraction directory (default: same as zipfile name)', 
                                default=None)
    
    args = parser.parse_args()
    
    if args.command == 'compress':
        source = args.source
        if args.output:
            output = args.output
        else:
            output = source + '.zip' if not source.endswith('.zip') else source
        compress_file_or_folder(source, output)
    
    elif args.command == 'extract':
        zipfile_path = args.zipfile
        if args.destination:
            dest = args.destination
        else:
            # Remove .zip extension if present
            dest = os.path.splitext(zipfile_path)[0]
        extract_zip(zipfile_path, dest)
    
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
    input("\nPresione Enter para salir...")
