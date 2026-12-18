#!/usr/bin/env python3
"""Python runner and input validator for reb-ehsdt-technical-financial-prep."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "341",
  "slug": "reb-ehsdt-technical-financial-prep",
  "title": "Lập Hồ sơ dự thầu điện tử (E-HSDT) phần kỹ thuật, năng lực và tài chính",
  "description": "Hướng dẫn biên soạn, hoàn thiện, kiểm tra chéo và nộp Hồ sơ dự thầu điện tử (E-HSDT) trên Hệ thống mạng đấu thầu quốc gia bao gồm Webform năng lực, Đề xuất kỹ thuật, Biện pháp thi công và Đề xuất tài chính.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Ma trận tuân thủ E-HSMT",
      "detail": "Bảng kiểm các tiêu chí bắt buộc và thang điểm kỹ thuật đã trích xuất từ E-HSMT."
    },
    {
      "field": "Hồ sơ năng lực gốc của nhà thầu",
      "detail": "BCTC 3 năm, xác nhận hoàn thành nghĩa vụ thuế, hợp đồng tương tự + biên bản nghiệm thu/thanh lý, bằng cấp chứng chỉ nhân sự, giấy tờ thiết bị."
    },
    {
      "field": "Tài liệu đề xuất kỹ thuật & bảng giá",
      "detail": "Biện pháp tổ chức thi công, tiến độ thi công, sơ đồ tổ chức công trường, thông số kỹ thuật hàng hóa (catalogue) và bảng chiết tính giá dự thầu."
    },
    {
      "field": "Bảo lãnh dự thầu / Cam kết tín dụng",
      "detail": "Thư bảo lãnh dự thầu (bản điện tử hoặc bản scan kèm bản gốc nộp theo quy định) và cam kết cung cấp tín dụng ngân hàng (nếu E-HSMT yêu cầu)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn bị và kiểm tra tính hợp lệ của Bảo đảm dự thầu & Tư cách hợp lệ",
      "actions": [
        "Phát hành Bảo lãnh dự thầu đúng tên Bên mời thầu, đúng tên/mã gói thầu, đúng số tiền, đúng thời hạn hiệu lực (>= hiệu lực E-HSDT + 30 ngày) và có điều khoản thanh toán vô điều kiện.",
        "Kiểm tra Đơn dự thầu trên Webform: đảm bảo không có điều kiện ràng buộc làm sai lệch bản chất mời thầu."
      ]
    },
    {
      "stepTitle": "Nhập liệu Webform Năng lực kinh nghiệm và đính kèm chứng minh",
      "actions": [
        "Kê khai chính xác từng Hợp đồng tương tự, Nhân sự chủ chốt và Thiết bị thi công lên Webform; đảm bảo nhân sự không bị trùng lịch huy động ở gói thầu khác đang thực hiện.",
        "Đính kèm file scan rõ nét, đầy đủ (Hợp đồng, Biên bản nghiệm thu hoàn thành, Hóa đơn/Thanh lý; Bằng cấp, Chứng chỉ hành nghề, Hợp đồng lao động/BHXH)."
      ]
    },
    {
      "stepTitle": "Biên soạn Đề xuất kỹ thuật bám sát thang điểm E-HSMT",
      "actions": [
        "Viết Thuyết minh biện pháp thi công chi tiết cho từng hạng mục chính, kết hợp sơ đồ mặt bằng tổ chức công trường, tiến độ thi công (Gantt Chart) và biểu đồ huy động nhân lực/máy móc.",
        "Trình bày rõ kế hoạch Quản lý chất lượng (QA/QC), An toàn lao động (HSE), Vệ sinh môi trường, PCCC và tiến độ bảo hành đúng yêu cầu E-HSMT."
      ]
    },
    {
      "stepTitle": "Lập Đề xuất tài chính và kiểm tra lỗi số học / giảm giá",
      "actions": [
        "Nhập đơn giá dự thầu vào bảng giá tổng hợp trên Webform, kiểm tra đơn vị tính và khối lượng khớp tuyệt đối với E-HSMT.",
        "Nếu có Thư giảm giá, kiểm tra cách tính giảm giá (giảm theo tỷ lệ % đồng đều hay giảm trực tiếp bằng số tiền) và điền đúng ô quy định trên Webform."
      ]
    },
    {
      "stepTitle": "Rà soát chéo 48h trước đóng thầu và ký số nộp E-HSDT",
      "actions": [
        "Kiểm tra chéo 100% đầu mục theo Ma trận tuân thủ, đảm bảo không có file đính kèm bị lỗi font, thiếu trang hoặc không mở được.",
        "Thực hiện ký số và nộp E-HSDT trên Hệ thống trước thời điểm đóng thầu tối thiểu 4-6 giờ để dự phòng sự cố mạng hoặc nghẽn hệ thống."
      ]
    }
  ],
  "rules": [
    "Giá dự thầu sau giảm giá = Tổng giá dự thầu trước giảm giá x (1 - Tỷ lệ giảm giá %), đảm bảo không vượt giá gói thầu được duyệt.",
    "Với gói thầu 1 giai đoạn 2 túi hồ sơ: Không được để lộ thông tin về giá dự thầu trong túi Hồ sơ đề xuất kỹ thuật (E-HSĐXKT), nếu không sẽ bị loại trực tiếp.",
    "Thời điểm nộp E-HSDT hợp lệ được tính theo đồng hồ máy chủ của Hệ thống mạng đấu thầu quốc gia tại thời điểm hoàn tất ký nộp thành công."
  ],
  "pitfalls": [
    "Kê khai nhân sự chủ chốt hoặc thiết bị chủ yếu đang bị trùng thời gian huy động với một gói thầu khác đã trúng thầu nhưng chưa hoàn thành.",
    "Nộp bản scan Hợp đồng tương tự nhưng thiếu Biên bản nghiệm thu hoàn thành hoặc Giấy xác nhận của Chủ đầu tư chứng minh giá trị đã thực hiện.",
    "Nộp thầu sát giờ đóng thầu (còn 15-30 phút) dẫn đến lỗi truyền tải file dung lượng lớn hoặc lỗi chữ ký số và không kịp xử lý."
  ],
  "checklist": [
    "Bộ E-HSDT hoàn chỉnh trên Webform và các tệp đính kèm được đặt tên khoa học.",
    "Hồ sơ Đề xuất kỹ thuật (Thuyết minh BPTC, Tiến độ, QA/QC, HSE, Bảo hành).",
    "Bảng tính giá dự thầu nội bộ (Cost Sheet) và Đề xuất tài chính khớp Webform.",
    "Checklist rà soát trước khi bấm nút Nộp E-HSDT (Pre-submission QA Checklist)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
