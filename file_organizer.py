"""
File Organizer
Author: [Your Name]
Automatically organizes files in a directory by their extension type.
"""
import os
import shutil
from datetime import datetime

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx", ".odt"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Code": [".py", ".c", ".cpp", ".java", ".js", ".html", ".css", ".php", ".rb"],
    "Executables": [".exe", ".msi", ".dmg", ".deb", ".rpm"],
    "Data": [".json", ".xml", ".csv", ".sql", ".db"]
}

def get_category(extension):
    ext = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions: return category
    return "Others"

def organize_directory(source_dir, create_log=True):
    if not os.path.isdir(source_dir):
        print(f"Error: '{source_dir}' is not a valid directory.")
        return None
    stats = {}; moved_files = []; skipped_files = []
    print(f"\nOrganizing: {source_dir}")
    print("-" * 50)
    files = [f for f in os.listdir(source_dir) if os.path.isfile(os.path.join(source_dir, f))]
    if not files: print("No files to organize."); return stats
    print(f"Found {len(files)} files to organize.\n")
    for filename in files:
        if filename.startswith('.'): skipped_files.append((filename, "Hidden file")); continue
        _, extension = os.path.splitext(filename)
        if not extension: skipped_files.append((filename, "No extension")); continue
        category = get_category(extension)
        category_path = os.path.join(source_dir, category)
        if not os.path.exists(category_path): os.makedirs(category_path); print(f"Created folder: {category}/")
        src_path = os.path.join(source_dir, filename)
        dest_path = os.path.join(category_path, filename)
        if os.path.exists(dest_path):
            base, ext = os.path.splitext(filename); counter = 1
            while os.path.exists(dest_path):
                new_name = f"{base}_{counter}{ext}"; dest_path = os.path.join(category_path, new_name); counter += 1
            filename = os.path.basename(dest_path)
        try:
            shutil.move(src_path, dest_path); moved_files.append((filename, category))
            stats[category] = stats.get(category, 0) + 1
            print(f"  {filename} -> {category}/")
        except Exception as e: skipped_files.append((filename, str(e))); print(f"  Error: {e}")
    print("\n" + "=" * 50 + "\nSUMMARY\n" + "=" * 50)
    print(f"Files organized: {sum(stats.values())}")
    if stats:
        print("\nBy category:")
        for cat, count in sorted(stats.items()): print(f"  {cat}: {count} files")
    if skipped_files:
        print(f"\nSkipped: {len(skipped_files)} files")
        for name, reason in skipped_files[:5]: print(f"  - {name}: {reason}")
    if create_log and moved_files:
        log_name = f"organize_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        log_path = os.path.join(source_dir, log_name)
        with open(log_path, 'w') as log:
            log.write(f"File Organization Log\nDate: {datetime.now()}\nDirectory: {source_dir}\n\nFiles Moved:\n")
            for f, c in moved_files: log.write(f"  {f} -> {c}/\n")
        print(f"\nLog saved: {log_name}")
    return stats

def preview_organization(source_dir):
    if not os.path.isdir(source_dir): print(f"Error: '{source_dir}' not valid."); return
    files = [f for f in os.listdir(source_dir) if os.path.isfile(os.path.join(source_dir, f))]
    if not files: print("No files found."); return
    print(f"\n--- PREVIEW MODE ---\nDirectory: {source_dir}\nFiles found: {len(files)}\n")
    categories = {}
    for filename in files:
        if filename.startswith('.'): continue
        _, ext = os.path.splitext(filename)
        if ext:
            cat = get_category(ext)
            categories.setdefault(cat, []).append(filename)
    for category, cat_files in sorted(categories.items()):
        print(f"{category}/ ({len(cat_files)} files)")
        for f in cat_files[:3]: print(f"  +- {f}")
        if len(cat_files) > 3: print(f"  +- ... and {len(cat_files) - 3} more")
        print()

def show_categories():
    print("\n--- Supported Categories ---\n")
    for category, extensions in FILE_CATEGORIES.items():
        print(f"{category}:\n  {', '.join(extensions)}\n")

def display_menu():
    print("\n" + "=" * 40 + "\n        FILE ORGANIZER\n" + "=" * 40)
    print("1. Organize a directory\n2. Preview organization")
    print("3. View supported categories\n4. Exit")
    print("=" * 40)

def main():
    print("Welcome to File Organizer!")
    while True:
        display_menu()
        try: choice = int(input("Enter choice (1-4): "))
        except ValueError: print("Please enter a number."); continue
        if choice == 1:
            path = input("\nEnter directory path: ").strip()
            if path: organize_directory(path)
        elif choice == 2:
            path = input("\nEnter directory path: ").strip()
            if path: preview_organization(path)
        elif choice == 3: show_categories()
        elif choice == 4: print("\nGoodbye!"); break
        else: print("Invalid choice.")

if __name__ == "__main__":
    main()
