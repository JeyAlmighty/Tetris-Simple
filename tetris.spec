from PyInstaller.utils.hooks import collect_data_files

pgzero_datas = collect_data_files("pgzero")

a = Analysis(
    ["main.py"],
    pathex=[],
    binaries=[],
    datas=pgzero_datas,
    hiddenimports=[
        "pgzero",
        "pgzero.actor",
        "pgzero.game",
        "pgzero.keyboard",
        "pgzero.clock",
        "pgzero.loaders",
        "pgzero.music",
        "pgzero.sound",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="Tetris",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    icon="tetris.ico",
)