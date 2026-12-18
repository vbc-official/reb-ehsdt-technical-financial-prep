#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="341"
SKILL_SLUG="reb-ehsdt-technical-financial-prep"
REPO_URL="https://github.com/vbc-official/reb-ehsdt-technical-financial-prep.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Ma trận tuân thủ E-HSMT" "Bảng kiểm các tiêu chí bắt buộc và thang điểm kỹ thuật đã trích xuất từ E-HSMT."
  printf '  - %s: %s\n' "Hồ sơ năng lực gốc của nhà thầu" "BCTC 3 năm, xác nhận hoàn thành nghĩa vụ thuế, hợp đồng tương tự + biên bản nghiệm thu/thanh lý, bằng cấp chứng chỉ nhân sự, giấy tờ thiết bị."
  printf '  - %s: %s\n' "Tài liệu đề xuất kỹ thuật & bảng giá" "Biện pháp tổ chức thi công, tiến độ thi công, sơ đồ tổ chức công trường, thông số kỹ thuật hàng hóa (catalogue) và bảng chiết tính giá dự thầu."
  printf '  - %s: %s\n' "Bảo lãnh dự thầu / Cam kết tín dụng" "Thư bảo lãnh dự thầu (bản điện tử hoặc bản scan kèm bản gốc nộp theo quy định) và cam kết cung cấp tín dụng ngân hàng (nếu E-HSMT yêu cầu)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ E-HSDT hoàn chỉnh trên Webform và các tệp đính kèm được đặt tên khoa học."
  printf '%s\n' "2. [ ] Hồ sơ Đề xuất kỹ thuật (Thuyết minh BPTC, Tiến độ, QA/QC, HSE, Bảo hành)."
  printf '%s\n' "3. [ ] Bảng tính giá dự thầu nội bộ (Cost Sheet) và Đề xuất tài chính khớp Webform."
  printf '%s\n' "4. [ ] Checklist rà soát trước khi bấm nút Nộp E-HSDT (Pre-submission QA Checklist)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
