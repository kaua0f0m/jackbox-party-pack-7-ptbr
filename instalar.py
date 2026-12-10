# -*- coding: utf-8 -*-
"""Instalador da traducao PT-BR do The Jackbox Party Pack 7.

Uso:
  python instalar.py                 menu interativo
  python instalar.py --instalar      instala (acha o jogo sozinho)
  python instalar.py --desinstalar   restaura os arquivos originais
  python instalar.py --pasta "C:\\...\\The Jackbox Party Pack 7" --instalar
"""
import argparse
import os
import re
import shutil
import sys

GAME_DIR_NAME = "The Jackbox Party Pack 7"
BACKUP_DIR_NAME = "_backup_ptbr"
MARKER = "instalado.txt"


def base_dir():
    # No .exe (PyInstaller) os arquivos ficam em sys._MEIPASS
    return getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))


FILES_DIR = os.path.join(base_dir(), "files")


# ---------------------------------------------------------------- busca do jogo
def steam_roots():
    roots = []
    try:
        import winreg
        for hive, key, val in (
            (winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam", "SteamPath"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Valve\Steam", "InstallPath"),
        ):
            try:
                with winreg.OpenKey(hive, key) as k:
                    roots.append(winreg.QueryValueEx(k, val)[0])
            except OSError:
                pass
    except ImportError:
        pass
    roots += [r"C:\Program Files (x86)\Steam", r"C:\Program Files\Steam"]
    out = []
    for r in roots:
        r = os.path.normpath(r)
        if os.path.isdir(r) and r.lower() not in [o.lower() for o in out]:
            out.append(r)
    return out


def library_folders():
    libs = []
    for root in steam_roots():
        libs.append(root)
        vdf = os.path.join(root, "steamapps", "libraryfolders.vdf")
        try:
            with open(vdf, encoding="utf-8", errors="replace") as f:
                txt = f.read()
        except OSError:
            continue
        for m in re.finditer(r'"path"\s+"([^"]+)"', txt):
            libs.append(m.group(1).replace("\\\\", "\\"))
    seen, out = set(), []
    for l in libs:
        l = os.path.normpath(l)
        if l.lower() not in seen:
            seen.add(l.lower())
            out.append(l)
    return out


def is_game_dir(path):
    return (os.path.isfile(os.path.join(path, "gameManifest.json"))
            and os.path.isdir(os.path.join(path, "games", "Quiplash3")))


def find_game():
    for lib in library_folders():
        p = os.path.join(lib, "steamapps", "common", GAME_DIR_NAME)
        if is_game_dir(p):
            return p
    return None


# ---------------------------------------------------------------- arquivos
def translated_files():
    out = []
    for dp, _, fns in os.walk(FILES_DIR):
        for fn in fns:
            out.append(os.path.relpath(os.path.join(dp, fn), FILES_DIR))
    return sorted(out)


def install(game):
    files = translated_files()
    if not files:
        raise SystemExit("ERRO: pasta 'files' nao encontrada ao lado do instalador.")
    bdir = os.path.join(game, BACKUP_DIR_NAME)
    already = os.path.isfile(os.path.join(bdir, MARKER))
    missing = [r for r in files if not os.path.isfile(os.path.join(game, r))]
    if missing:
        print(f"AVISO: {len(missing)} arquivo(s) nao existem no jogo (versao diferente?). "
              f"Ex.: {missing[0]}")
    backed = copied = 0
    for rel in files:
        dst = os.path.join(game, rel)
        bak = os.path.join(bdir, rel)
        # So guarda o original se ainda nao houver backup (reinstalar nao
        # pode sobrescrever o original com a traducao).
        if os.path.isfile(dst) and not os.path.exists(bak):
            os.makedirs(os.path.dirname(bak), exist_ok=True)
            shutil.copy2(dst, bak)
            backed += 1
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(FILES_DIR, rel), dst)
        copied += 1
    os.makedirs(bdir, exist_ok=True)
    with open(os.path.join(bdir, MARKER), "w", encoding="utf-8") as f:
        f.write("Backup dos arquivos originais (ingles) feito pelo instalador PT-BR.\n"
                "Para voltar ao ingles, rode o instalador e escolha 'Desinstalar'.\n")
    print(f"\nPronto! {copied} arquivos traduzidos instalados"
          + (" (reinstalacao)." if already else f"; {backed} originais salvos em {BACKUP_DIR_NAME}\\."))


def uninstall(game):
    bdir = os.path.join(game, BACKUP_DIR_NAME)
    if not os.path.isdir(bdir):
        raise SystemExit("Nao achei o backup (_backup_ptbr). A traducao nao parece instalada.\n"
                         "Se precisar, use 'Verificar integridade dos arquivos' na Steam.")
    restored = 0
    for dp, _, fns in os.walk(bdir):
        for fn in fns:
            src = os.path.join(dp, fn)
            rel = os.path.relpath(src, bdir)
            if rel == MARKER:
                continue
            dst = os.path.join(game, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
            restored += 1
    shutil.rmtree(bdir)
    print(f"\nPronto! {restored} arquivos originais restaurados. O jogo voltou ao ingles.")


# ---------------------------------------------------------------- interface
def ask_path():
    while True:
        p = input("Cole o caminho da pasta 'The Jackbox Party Pack 7' (ou Enter para sair): ").strip().strip('"')
        if not p:
            raise SystemExit(0)
        if is_game_dir(p):
            return p
        print("Essa pasta nao parece ser a do Party Pack 7. Tente de novo.")


def main():
    ap = argparse.ArgumentParser(description="Traducao PT-BR do The Jackbox Party Pack 7")
    ap.add_argument("--pasta", help="pasta do jogo (se nao informar, procura na Steam)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--instalar", action="store_true")
    g.add_argument("--desinstalar", action="store_true")
    a = ap.parse_args()
    interactive = not (a.instalar or a.desinstalar)

    print("=" * 60)
    print(" The Jackbox Party Pack 7 - Traducao PT-BR")
    print("=" * 60)

    if a.pasta:
        game = a.pasta
        if not is_game_dir(game):
            raise SystemExit(f"ERRO: '{game}' nao parece ser a pasta do Party Pack 7.")
    else:
        game = find_game()
        if game:
            print(f"Jogo encontrado em:\n  {game}")
        elif interactive:
            print("Nao achei o jogo automaticamente.")
            game = ask_path()
        else:
            raise SystemExit("ERRO: jogo nao encontrado. Use --pasta \"caminho\".")

    if interactive:
        installed = os.path.isdir(os.path.join(game, BACKUP_DIR_NAME))
        print(f"\nStatus: traducao {'INSTALADA' if installed else 'nao instalada'}\n")
        print("  1) Instalar / atualizar traducao PT-BR")
        print("  2) Desinstalar (voltar ao ingles)")
        print("  0) Sair")
        op = input("\nEscolha: ").strip()
        if op == "1":
            a.instalar = True
        elif op == "2":
            a.desinstalar = True
        else:
            return

    try:
        if a.instalar:
            install(game)
        else:
            uninstall(game)
    except PermissionError as e:
        raise SystemExit(f"\nERRO de permissao: {e}\n"
                         "Feche o jogo e tente executar o instalador como administrador.")


if __name__ == "__main__":
    try:
        main()
    finally:
        if len(sys.argv) == 1:
            try:
                input("\nAperte Enter para fechar...")
            except EOFError:
                pass
