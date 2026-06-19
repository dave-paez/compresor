#!/usr/bin/env python3
import os
import sys
import zipfile

def list_files(directory, exclude_zip=False, include_only_zip=False):
    """List files in directory with filtering options.

    Args:
        directory: Directory to scan
        exclude_zip: If True, exclude .zip files
        include_only_zip: If True, include only .zip files

    Returns:
        Sorted list of filenames matching criteria
    """
    files = []
    try:
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isfile(item_path):
                if include_only_zip:
                    if item.lower().endswith('.zip'):
                        files.append(item)
                elif exclude_zip:
                    if not item.lower().endswith('.zip'):
                        files.append(item)
                else:
                    files.append(item)
    except OSError as e:
        print(f"Error reading directory: {e}")
    return sorted(files)

def compress_file(source_path, output_zip=None):
    """Compress a file into a zip archive."""
    if not os.path.exists(source_path):
        print(f"Error: Source '{source_path}' does not exist.")
        return False

    if output_zip is None:
        output_zip = source_path + '.zip'

    try:
        with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
            arcname = os.path.basename(source_path)
            zipf.write(source_path, arcname)
        print(f"[OK] Comprimido: '{source_path}' -> '{output_zip}'")
        return True
    except Exception as e:
        print(f"Error al comprimir el archivo: {e}")
        return False

def extract_zip(zip_path, extract_to=None):
    """Extract a zip archive to a directory."""
    if not os.path.exists(zip_path):
        print(f"Error: Zip file '{zip_path}' does not exist.")
        return False

    if extract_to is None:
        # Remove .zip extension if present
        if zip_path.lower().endswith('.zip'):
            extract_to = zip_path[:-4]
        else:
            extract_to = zip_path + '_extracted'

    # If extract_to exists but is a file, append '_extracted' to avoid conflict
    if os.path.exists(extract_to) and not os.path.isdir(extract_to):
        extract_to = extract_to + '_extracted'

    try:
        if not os.path.exists(extract_to):
            os.makedirs(extract_to)

        with zipfile.ZipFile(zip_path, 'r') as zipf:
            zipf.extractall(extract_to)
        print(f"[OK] Descomprimido: '{zip_path}' -> '{extract_to}'")
        return True
    except Exception as e:
        print(f"Error al descomprimir el archivo: {e}")
        return False

def show_files_menu(files, action_type):
    """Show a menu of files for the user to select."""
    if not files:
        if action_type == "comprimir":
            print("No hay archivos disponibles para comprimir (todos los archivos .zip están excluidos).")
        else:
            print("No hay archivos .zip disponibles para descomprimir.")
        return None

    print(f"\nArchivos disponibles para {action_type}:")
    for i, file in enumerate(files, 1):
        print(f"  {i}. {file}")
    print("  0. Volver al menú principal")
    print()

    while True:
        try:
            choice_input = input(f"Seleccione el número del archivo a {action_type}: ").strip()
            if not choice_input:
                continue
            choice_idx = int(choice_input)

            if choice_idx == 0:
                return None
            elif 1 <= choice_idx <= len(files):
                return files[choice_idx - 1]
            else:
                print("Opción no válida. Por favor, seleccione un número de la lista.")
        except ValueError:
            print("Por favor, ingrese un número válido.")
        except KeyboardInterrupt:
            print("\n\nOperación cancelada por el usuario.")
            return None
        except EOFError:
            print("\n\nEntrada terminada. Saliendo...")
            return None

def main():
    print("=== Compresor/Descompresor Unificado ===\n")

    # Get current directory
    try:
        current_dir = os.getcwd()
    except OSError as e:
        print(f"Error getting current directory: {e}")
        return

    print(f"Directorio actual: {current_dir}\n")

    # Main menu loop
    while True:
        print("Seleccione una opción:")
        print("  1. Comprimir archivos")
        print("  2. Descomprimir archivos")
        print("  0. Salir")
        print()

        try:
            choice_input = input("Opción: ").strip()
            if not choice_input:
                continue
            choice_idx = int(choice_input)

            if choice_idx == 0:
                print("¡Hasta luego!")
                break
            elif choice_idx == 1:
                # Comprimir mode
                print("\n--- MODO COMPRESIÓN ---")
                files_to_compress = list_files(current_dir, exclude_zip=True)
                selected_file = show_files_menu(files_to_compress, "comprimir")

                if selected_file:
                    file_path = os.path.join(current_dir, selected_file)
                    print(f"\nHa seleccionado: {selected_file}")
                    confirm = input("¿Desea comprimir este archivo? (s/n): ").lower().strip()

                    if confirm in ['s', 'si', 'sí', 'y', 'yes']:
                        success = compress_file(file_path)
                        if success:
                            print("\n¡Compresión completada exitosamente!")
                        # Pause to let user see result
                        input("\nPresione Enter para continuar...")
                    else:
                        print("Operación de compresión cancelada.")
                        input("\nPresione Enter para continuar...")
                # If selected_file is None (user went back), just continue loop

            elif choice_idx == 2:
                # Descomprimir mode
                print("\n--- MODO DESCOMPRESIÓN ---")
                files_to_extract = list_files(current_dir, include_only_zip=True)
                selected_file = show_files_menu(files_to_extract, "descomprimir")

                if selected_file:
                    zip_path = os.path.join(current_dir, selected_file)
                    print(f"\nHa seleccionado: {selected_file}")

                    # Ask for destination folder
                    default_dest = os.path.splitext(zip_path)[0] if zip_path.lower().endswith('.zip') else zip_path + '_extracted'
                    dest_input = input(f"Carpeta de destino (predeterminado: '{default_dest}'): ").strip()

                    if not dest_input:
                        extract_to = default_dest
                    else:
                        extract_to = dest_input

                    confirm = input(f"¿Descomprimir '{selected_file}' en '{extract_to}'? (s/n): ").lower().strip()

                    if confirm in ['s', 'si', 'sí', 'y', 'yes']:
                        success = extract_zip(zip_path, extract_to)
                        if success:
                            print("\n¡Descompresión completada exitosamente!")
                        # Pause to let user see result
                        input("\nPresione Enter para continuar...")
                    else:
                        print("Operación de descompresión cancelada.")
                        input("\nPresione Enter para continuar...")
                # If selected_file is None (user went back), just continue loop

            else:
                print("Opción no válida. Por favor, seleccione 0, 1 o 2.")
                print()
        except ValueError:
            print("Por favor, ingrese un número válido.")
            print()
        except KeyboardInterrupt:
            print("\n\nOperación cancelada por el usuario.")
            break

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"Error inesperado: {e}")
    finally:
        try:
            input("\nPresione Enter para salir...")
        except:
            pass  # Ignore errors on final input