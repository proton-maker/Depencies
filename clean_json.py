import json
import re
import os
import sys

def process_file(file_path):
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    deleted_apps = []
    modified_nombre_fix = 0
    modified_errores = 0

    for cat_name, apps in list(data.items()):
        if isinstance(apps, dict):
            for app_id, app_info in list(apps.items()):
                if not isinstance(app_info, dict):
                    continue

                # 1. Check if app should be deleted:
                # AppID 3405690 or any errores item containing 'generate the Denuvo ticket'
                errs = app_info.get("errores", [])
                has_denuvo_ticket = any(isinstance(e, str) and "generate the Denuvo ticket" in e for e in errs)

                if app_id == "3405690" or has_denuvo_ticket:
                    del apps[app_id]
                    deleted_apps.append((app_id, app_info.get("name", "Unknown")))
                    continue

                # 2. Update nombre_fix: replace '- bypass' with 'gamefixer'
                nombre_fix = app_info.get("nombre_fix")
                if isinstance(nombre_fix, str) and "bypass" in nombre_fix:
                    new_nombre_fix = re.sub(r"\s*-\s*bypass\b", " gamefixer", nombre_fix).strip()
                    if new_nombre_fix != nombre_fix:
                        app_info["nombre_fix"] = new_nombre_fix
                        modified_nombre_fix += 1

                # 3. Update errores: replace 'delete the bypass' with 'delete the gamefixer'
                if isinstance(errs, list):
                    new_errs = []
                    for e in errs:
                        if isinstance(e, str) and "delete the bypass" in e:
                            new_e = e.replace("delete the bypass", "delete the gamefixer")
                            new_errs.append(new_e)
                            modified_errores += 1
                        else:
                            new_errs.append(e)
                    app_info["errores"] = new_errs

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"Processed: {file_path}")
    print(f"  Deleted apps ({len(deleted_apps)}): {deleted_apps}")
    print(f"  Modified nombre_fix count: {modified_nombre_fix}")
    print(f"  Modified errores count: {modified_errores}")

if __name__ == "__main__":
    target_files = sys.argv[1:] if len(sys.argv) > 1 else ["data.json", "gamefixer.json"]
    for tf in target_files:
        process_file(tf)
