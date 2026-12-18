import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
