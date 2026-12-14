#define RunKey "Software\Microsoft\Windows\CurrentVersion\Run"

[Setup]
AppId={{CE4ECB47-851D-4AF3-8861-0F44EBE11385}
AppName=Una
AppPublisher=DOGMA
AppVerName=Una
UninstallDisplayName=Una
UninstallDisplayIcon={app}\Una.exe
DefaultDirName={autopf}\Una
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
CloseApplications=force
SetupIconFile=..\assets\icon.ico
WizardSmallImageFile=..\assets\icon.png
WizardSmallImageFileDynamicDark=..\assets\icon.png
WizardStyle=modern dynamic
Compression=lzma2/max
SolidCompression=yes
OutputDir=..\dist
OutputBaseFilename=Una-Setup

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "startup"; Description: "Start with Windows"; Check: not IsUpgrade

[Files]
Source: "..\dist\Una\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\Una"; Filename: "{app}\Una.exe"; AppUserModelID: "una"

[Registry]
Root: HKCU; Subkey: "{#RunKey}"; ValueType: string; ValueName: "Una"; ValueData: """{app}\Una.exe"""; Tasks: startup

[Run]
Filename: "{app}\Una.exe"; Description: "{cm:LaunchProgram,Una}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "{sys}\taskkill.exe"; Parameters: "/f /im Una.exe"; Flags: runhidden; RunOnceId: "StopUna"

[Code]
function IsUpgrade: Boolean;
begin
  Result := RegKeyExists(HKEY_CURRENT_USER, 'Software\Microsoft\Windows\CurrentVersion\Uninstall\{#StringChange(SetupSetting("AppId"), "{{", "{")}_is1');
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usUninstall then
    RegDeleteValue(HKEY_CURRENT_USER, '{#RunKey}', 'Una');
end;
