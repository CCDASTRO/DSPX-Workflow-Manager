#define InstallerVersion "1.0.3"
#ifndef UpdateCheckerExe
  #error Build UpdateCheck.cs first and pass /DUpdateCheckerExe=<path to the compiled executable>.
#endif

[Setup]
AppId={{0BE96CD2-6B0D-4613-958E-8AA1E59412AC}
AppName=CCDASTRO DSPX Blueprints
AppVersion={#InstallerVersion}
AppPublisher=CCDASTRO
AppPublisherURL=https://github.com/CCDASTRO/DSPX-Workflow-Manager
DefaultDirName={localappdata}\CCDASTRO\DSPX Blueprints
DisableDirPage=yes
DisableProgramGroupPage=yes
DisableWelcomePage=no
PrivilegesRequired=lowest
MinVersion=10.0
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=no
RestartApplications=no
OutputBaseFilename=CCDASTRO-DSPX-Blueprints-Setup-{#InstallerVersion}

[Tasks]
Name: "autoupdates"; Description: "Check for DSPX blueprint updates at Windows sign-in"; Flags: unchecked

[Icons]
Name: "{userprograms}\CCDASTRO DSPX Blueprints\Open DSPX Scripts Folder"; Filename: "{win}\explorer.exe"; Parameters: """{app}\Scripts"""
Name: "{userprograms}\CCDASTRO DSPX Blueprints\Check for Updates"; Filename: "{app}\DSPX-Blueprint-Update.exe"; Parameters: "{#InstallerVersion} manual"
Name: "{userstartup}\CCDASTRO DSPX Blueprint Updates"; Filename: "{app}\DSPX-Blueprint-Update.exe"; Parameters: "{#InstallerVersion} automatic"; Tasks: autoupdates

[InstallDelete]
Type: files; Name: "{userstartup}\CCDASTRO DSPX Blueprint Updates.lnk"; Tasks: not autoupdates

[UninstallDelete]
Type: files; Name: "{app}\last-update-check.txt"

[Files]
Source: "..\scripts\CCDASTRO Check for Updates.py"; DestDir: "{app}\Scripts"; Flags: ignoreversion confirmoverwrite
Source: "{#UpdateCheckerExe}"; DestDir: "{app}"; DestName: "DSPX-Blueprint-Update.exe"; Flags: ignoreversion
Source: "..\workflows\CCDASTRO Workflow Manager.awf"; DestDir: "{code:GetBlueprintFolder}"; Flags: ignoreversion confirmoverwrite
Source: "..\workflows\CCDASTRO Workflow Manager - Advanced Passes.awf"; DestDir: "{code:GetBlueprintFolder}"; Flags: ignoreversion confirmoverwrite
Source: "..\workflows\CCDASTRO Workflow Manager - Linear Color Profiles.awf"; DestDir: "{code:GetBlueprintFolder}"; Flags: ignoreversion confirmoverwrite

[Messages]
FinishedLabel=The three CCDASTRO blueprints are installed.%n%nIn DSPX, reopen Process > Workflows to find them. DSPX asks for approval when you first run a blueprint or its contents change.%n%nFor Check for Updates in DSPX, choose Scripts > Run Without Image and select CCDASTRO Check for Updates.py from the folder shown by Start > CCDASTRO DSPX Blueprints > Open DSPX Scripts Folder.

[Code]
var
  BlueprintPage: TInputDirWizardPage;

procedure InitializeWizard;
var
  RequestedFolder: String;
begin
  BlueprintPage := CreateInputDirPage(wpWelcome,
    'Confirm the DSPX Blueprints folder',
    'Choose the folder that DSPX scans for blueprints.',
    'In DSPX, open Edit > Preferences > Workflows. Copy the path shown under Your blueprints, or use Open Folder to find it. Then paste or browse to that exact Blueprints folder below.',
    False, '');
  BlueprintPage.Add('DSPX Blueprints folder:');
  RequestedFolder := ExpandConstant('{param:BLUEPRINTS|}');
  if RequestedFolder <> '' then
    BlueprintPage.Values[0] := RequestedFolder
  else if not WizardSilent then
    BlueprintPage.Values[0] := GetPreviousData('BlueprintFolder', '');
end;

function GetBlueprintFolder(Param: String): String;
begin
  Result := RemoveBackslashUnlessRoot(Trim(BlueprintPage.Values[0]));
end;

function FolderError: String;
var
  Folder: String;
begin
  Result := '';
  Folder := GetBlueprintFolder('');
  if (Length(Folder) < 3) or
     ((Copy(Folder, 2, 2) <> ':\') and (Copy(Folder, 1, 2) <> '\\')) or
     (CompareText(ExtractFileName(Folder), 'Blueprints') <> 0) or
     (not DirExists(ExtractFileDir(Folder))) then
    Result := 'Select the full Blueprints folder shown in DSPX. Its parent DSPX data folder must already exist.';
end;

function NextButtonClick(CurPageID: Integer): Boolean;
var
  ErrorText: String;
begin
  Result := True;
  if CurPageID = BlueprintPage.ID then begin
    ErrorText := FolderError;
    if ErrorText <> '' then begin
      if WizardSilent then
        Log(ErrorText)
      else
        MsgBox(ErrorText, mbError, MB_OK);
      Result := False;
    end;
  end;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
begin
  Result := FolderError;
end;

function UpdateReadyMemo(Space, NewLine, MemoUserInfoInfo, MemoDirInfo,
  MemoTypeInfo, MemoComponentsInfo, MemoGroupInfo, MemoTasksInfo: String): String;
begin
  Result := 'DSPX Blueprints folder:' + NewLine + Space + GetBlueprintFolder('');
end;

procedure RegisterPreviousData(PreviousDataKey: Integer);
begin
  SetPreviousData(PreviousDataKey, 'BlueprintFolder', GetBlueprintFolder(''));
end;
