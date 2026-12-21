# -*- coding: utf-8 -*-
<#
  王者口算 · 一键验收
  用法：在任意目录执行
      powershell -NoProfile -ExecutionPolicy Bypass -File '.\验证\一键验收.ps1'
  可选参数：
      -SkipBuild      跳过重新构建（只验现有产物）
      -Out <路径>     指定要验收的产物（默认 项目根\王者口算.html）

  检查项（顺序执行，任一 FAIL 即汇总报错并返回退出码 1）：
      1. 运行时定位：Python / Node（优先 harness 自带，其次 PATH）
      2. 源码 JS 语法：抽 _template.html 的 <script> 段跑 node --check
      3. 题库体检：_check_quality.py（结构/答案/名次分布/重复）
      4. 占位符检查：模板不得残留未替换的 __XX__
      5. 重新构建：build.ps1（除非 -SkipBuild）
      6. 产物 JS 语法：抽产物 <script> 段跑 node --check
      7. 产物题库复检：确保构建未破坏题库
#>
param(
    [switch]$SkipBuild,
    [string]$Out = ''
)
$ErrorActionPreference = 'Stop'
$ROOT = Split-Path -Parent $PSScriptRoot        # 项目根
$ASSETS = Join-Path $ROOT 'assets'
$TPL = Join-Path $ASSETS '_template.html'
if(-not $Out){ $Out = Join-Path $ROOT '王者口算.html' }

$results = @()
function Add-R($name, $ok, $detail){
    $script:results += [pscustomobject]@{ 项目=$name; 结果=$(if($ok){'PASS'}else{'FAIL'}); 说明=$detail }
    $color = if($ok){'Green'}else{'Red'}
    Write-Host ("[{0}] {1} — {2}" -f $(if($ok){'PASS'}else{'FAIL'}), $name, $detail) -ForegroundColor $color
}

# ---------- 1. 运行时定位 ----------
$py = $null; $node = $null
$ds = Join-Path $env:USERPROFILE '.dsh\dsh-runtimes\dsh-primary-runtime\dependencies'
$candsPy = @(
    (Join-Path $ds 'python\python.exe'),
    (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'),
    'python.exe'
)
foreach($c in $candsPy){
    try{ $v = & $c --version 2>&1; if($LASTEXITCODE -eq 0 -and $v -match 'Python'){ $py = $c; break } }catch{}
}
$candsNode = @(
    (Join-Path $ds 'node\bin\node.exe'),
    'node.exe'
)
foreach($c in $candsNode){
    try{ $v = & $c --version 2>&1; if($LASTEXITCODE -eq 0 -and $v -match '^v'){ $node = $c; break } }catch{}
}
Add-R '运行时定位' ($py -and $node) ("Python={0} ; Node={1}" -f $(if($py){$py}else{'未找到'}), $(if($node){$node}else{'未找到'}))
if(-not $py -or -not $node){
    $results | Format-Table -AutoSize | Out-String | Write-Host
    exit 1
}
$env:PYTHONIOENCODING = 'utf-8'

# ---------- 临时目录 ----------
$tmp = Join-Path $env:TEMP ('wzks_verify_' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $tmp | Out-Null

function Extract-Scripts([string]$html, [string]$prefix){
    $code = @'
import re,sys
s=open(sys.argv[1],encoding="utf-8").read()
parts=re.findall(r'<script[^>]*>(.*?)</script>', s, re.S)
out=sys.argv[2]
for i,p in enumerate(parts):
    open(f"{out}/{sys.argv[3]}{i}.js","w",encoding="utf-8").write(p)
print(len(parts))
'@
    $n = $code | & $py - $html $tmp $prefix
    return [int]$n
}

function Check-Syntax([string]$prefix, [int]$count, [string]$label){
    $bad = @()
    for($i=0;$i -lt $count;$i++){
        $f = Join-Path $tmp "$prefix$i.js"
        $o = & $node --check $f 2>&1
        if($LASTEXITCODE -ne 0){ $bad += "段$i" }
    }
    Add-R $label ($bad.Count -eq 0) $(if($bad.Count -eq 0){"$count 段语法检查通过"}else{"失败段：" + ($bad -join ',')})
}

try{
    # ---------- 2. 源码语法 ----------
    $n1 = Extract-Scripts $TPL 'src'
    Check-Syntax 'src' $n1 '源码 JS 语法'

    # ---------- 3. 题库体检 ----------
    $chk = Join-Path $ASSETS 'bank\_check_quality.py'
    $o = & $py $chk $TPL 2>&1
    $ok = ($LASTEXITCODE -eq 0)
    $tail = ($o | Select-Object -Last 1)
    Add-R '题库体检（源码）' $ok $tail

    # 注意：源码模板本来就该有占位符（__XX__），构建时才替换；占位符保护要查的是"产物"。
    # ---------- 5. 构建 ----------
    if($SkipBuild){
        Add-R '重新构建' $true '跳过（-SkipBuild）'
    }else{
        $b = Join-Path $ASSETS 'build.ps1'
        $o = & powershell -NoProfile -ExecutionPolicy Bypass -File $b 2>&1
        $ok = ($LASTEXITCODE -eq 0)
        Add-R '重新构建产物' $ok (($o | Select-Object -Last 1))
    }

    # ---------- 6. 产物语法 ----------
    if(Test-Path $Out){
        $n2 = Extract-Scripts $Out 'out'
        Check-Syntax 'out' $n2 '产物 JS 语法'
        # ---------- 产物占位符保护 ----------
        $outText = Get-Content -LiteralPath $Out -Raw -Encoding UTF8
        $ph = [regex]::Matches($outText, '__[A-Z0-9]+__') | ForEach-Object { $_.Value } | Select-Object -Unique
        Add-R '产物占位符检查' ($ph.Count -eq 0) $(if($ph.Count -eq 0){'无残留占位符'}else{'残留：' + ($ph -join ',')})
        # ---------- 7. 产物题库复检 ----------
        $o = & $py $chk $Out 2>&1
        Add-R '题库体检（产物）' ($LASTEXITCODE -eq 0) (($o | Select-Object -Last 1))
    }else{
        Add-R '产物检查' $false "产物不存在：$Out"
    }
}catch{
    Add-R '执行异常' $false $_.Exception.Message
}finally{
    # 清理临时目录
    Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
}

# ---------- 汇总 ----------
Write-Host "`n========== 验收汇总 ==========" -ForegroundColor Cyan
$results | Format-Table -AutoSize | Out-String | Write-Host
$fails = @($results | Where-Object { $_.结果 -eq 'FAIL' })
if($fails.Count){
    Write-Host ("结果：FAIL（{0} 项未通过）" -f $fails.Count) -ForegroundColor Red
    exit 1
}else{
    Write-Host ("结果：PASS（{0}/{0} 全部通过）" -f $results.Count) -ForegroundColor Green
    exit 0
}
