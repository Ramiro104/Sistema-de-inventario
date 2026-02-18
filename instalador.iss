[Setup]
AppName=Sistema de Inventario
AppVersion=1.0
DefaultDirName={pf}\Sistema de Inventario
DefaultGroupName=Sistema de Inventario
OutputDir=.
OutputBaseFilename=Instalador_SistemaInventario
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\main.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Sistema de Inventario"; Filename: "{app}\main.exe"
Name: "{commondesktop}\Sistema de Inventario"; Filename: "{app}\main.exe"
