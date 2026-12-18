<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-ehsdt-technical-financial-prep.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-ehsdt-technical-financial-prep'
)

$ErrorActionPreference = 'Stop'
$SkillId = '341'
$SkillSlug = 'reb-ehsdt-technical-financial-prep'
$RepoUrl = 'https://github.com/vbc-official/reb-ehsdt-technical-financial-prep.git'

$RequiredInputs = @(
    @{ Field = 'Ma trận tuân thủ E-HSMT'; Detail = 'Bảng kiểm các tiêu chí bắt buộc và thang điểm kỹ thuật đã trích xuất từ E-HSMT.' },
    @{ Field = 'Hồ sơ năng lực gốc của nhà thầu'; Detail = 'BCTC 3 năm, xác nhận hoàn thành nghĩa vụ thuế, hợp đồng tương tự + biên bản nghiệm thu/thanh lý, bằng cấp chứng chỉ nhân sự, giấy tờ thiết bị.' },
    @{ Field = 'Tài liệu đề xuất kỹ thuật & bảng giá'; Detail = 'Biện pháp tổ chức thi công, tiến độ thi công, sơ đồ tổ chức công trường, thông số kỹ thuật hàng hóa (catalogue) và bảng chiết tính giá dự thầu.' },
    @{ Field = 'Bảo lãnh dự thầu / Cam kết tín dụng'; Detail = 'Thư bảo lãnh dự thầu (bản điện tử hoặc bản scan kèm bản gốc nộp theo quy định) và cam kết cung cấp tín dụng ngân hàng (nếu E-HSMT yêu cầu).' }
)
$Checklist = @(
    'Bộ E-HSDT hoàn chỉnh trên Webform và các tệp đính kèm được đặt tên khoa học.',
    'Hồ sơ Đề xuất kỹ thuật (Thuyết minh BPTC, Tiến độ, QA/QC, HSE, Bảo hành).',
    'Bảng tính giá dự thầu nội bộ (Cost Sheet) và Đề xuất tài chính khớp Webform.',
    'Checklist rà soát trước khi bấm nút Nộp E-HSDT (Pre-submission QA Checklist).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập Hồ sơ dự thầu điện tử (E-HSDT) phần kỹ thuật, năng lực và tài chính'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
