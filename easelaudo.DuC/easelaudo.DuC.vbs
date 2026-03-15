Dim fso, shell, pasta, python_dir, python_exe

Set fso   = CreateObject("Scripting.FileSystemObject")
Set shell = CreateObject("WScript.Shell")

pasta      = fso.GetParentFolderName(WScript.ScriptFullName)
python_dir = pasta & "\python"
python_exe = python_dir & "\python.exe"

' Oculta a pasta
shell.Run "cmd /c attrib +h """ & pasta & """", 0, True

' Cria atalho .lnk com icone na pasta pai
Dim pasta_pai, lnk_path, lnk, ico
pasta_pai = fso.GetParentFolderName(pasta)
lnk_path  = pasta_pai & "\easelaudo.DuC.lnk"
ico       = pasta & "\Imagens\Imagem_do_icone.ico"
If Not fso.FileExists(lnk_path) Then
    Set lnk = shell.CreateShortcut(lnk_path)
    lnk.TargetPath       = WScript.ScriptFullName
    lnk.WorkingDirectory = pasta
    lnk.IconLocation     = ico
    lnk.Description      = "EaseLaudo.DuC"
    lnk.Save()
End If

' Baixa Python embarcado se nao existir
If Not fso.FileExists(python_exe) Then
    Dim http, stream, zip_path, ps_unzip
    zip_path = pasta & "\python_emb.zip"
    Set http = CreateObject("MSXML2.ServerXMLHTTP.6.0")
    http.Open "GET", "https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip", False
    http.setTimeouts 0, 60000, 60000, 60000
    http.Send
    Set stream = CreateObject("ADODB.Stream")
    stream.Type = 1 : stream.Open
    stream.Write http.ResponseBody
    stream.SaveToFile zip_path, 2 : stream.Close
    shell.Run "powershell -NoProfile -Command ""Expand-Archive -Path '" & zip_path & "' -DestinationPath '" & python_dir & "' -Force""", 0, True
    If fso.FileExists(zip_path) Then fso.DeleteFile zip_path
    ' Habilita site-packages
    Dim pth_path, ts, content
    pth_path = python_dir & "\python311._pth"
    If fso.FileExists(pth_path) Then
        Set ts = fso.OpenTextFile(pth_path, 1)
        content = ts.ReadAll : ts.Close
        content = Replace(content, "#import site", "import site")
        Set ts = fso.OpenTextFile(pth_path, 2)
        ts.Write content : ts.Close
    End If
    ' Instala pip
    Dim pip_path
    pip_path = pasta & "\get-pip.py"
    Set http = CreateObject("MSXML2.ServerXMLHTTP.6.0")
    http.Open "GET", "https://bootstrap.pypa.io/get-pip.py", False
    http.setTimeouts 0, 60000, 60000, 60000
    http.Send
    Set stream = CreateObject("ADODB.Stream")
    stream.Type = 1 : stream.Open
    stream.Write http.ResponseBody
    stream.SaveToFile pip_path, 2 : stream.Close
    shell.Run """" & python_exe & """ """ & pip_path & """", 0, True
    If fso.FileExists(pip_path) Then fso.DeleteFile pip_path
End If

' Instala Flask se necessario
Dim flask_dir
flask_dir = python_dir & "\Lib\site-packages\flask"
If Not fso.FolderExists(flask_dir) Then
    shell.Run """" & python_exe & """ -m pip install flask --no-warn-script-location", 0, True
End If

' Inicia Cerebro.py
shell.Run """" & python_exe & """ """ & pasta & "\Cerebro\Cerebro.py""", 0, False
