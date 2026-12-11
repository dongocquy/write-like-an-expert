#!/usr/bin/env python3
"""Test hồi quy cho ba script QA. Chạy: python3 scripts/selftest.py

Nguyên tắc: mỗi ca dương phải PASS, mỗi ca âm phải FAIL. Một bộ test chỉ
đáng tin khi nó từng bắt được lỗi thật — các ca dưới đây được thêm vào
sau mỗi lỗi phát hiện trong quá trình dựng skill.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PY = sys.executable

FAILS = []


def run(script, *args):
    r = subprocess.run([PY, os.path.join(HERE, script), *args],
                       capture_output=True, text=True, cwd=ROOT)
    return r.returncode, r.stdout + r.stderr


def check(label, condition, detail=""):
    if condition:
        print(f"  ok    {label}")
    else:
        print(f"  FAIL  {label}  {detail}")
        FAILS.append(label)


# ---------------------------------------------------------------- dương tính
GOOD = {
    "PREP": "Dừng gói nâng cấp cổng thanh toán trong quý này vì lỗi gốc chưa xử lý. "
            "Tỷ lệ timeout quý 1/2026 là 1,8% tổng giao dịch, gấp ba lần mức 0,6% của quý 4/2025. "
            "Ngày 12/03, đỉnh 2.400 giao dịch/phút làm 180.000 đơn phải thử lại. "
            "Đề nghị chốt phương án dồn 3 kỹ sư, mốc kiểm tra 15/05.",
    "PAS": "Mỗi ngày đội đối soát đang phải sửa tay 180.000 đơn, mất 6 giờ công. "
           "Nếu giữ quy trình này đến quý 3, chi phí vận hành tăng 4,2 tỷ đồng và tỷ lệ sai sót lên 1,8%. "
           "Chúng tôi đề xuất tự động hóa khâu đối soát trong 4 tuần, mốc nghiệm thu 30/06.",
    "SCQA": "Năm 2025 hệ thống thanh toán chạy ổn định, giữ SLA 99,95% suốt bốn quý. "
            "Nhưng từ tháng 3/2026, lưu lượng tăng 40% sau đợt mở bán, đẩy p95 lên 37 giây. "
            "Vậy làm sao giữ SLA khi lưu lượng tiếp tục tăng trong quý 3? "
            "Chúng tôi tách hàng đợi đối soát khỏi luồng chính, triển khai trong 6 tuần.",
    "WSW": "Quý 1/2026 có 1,8% giao dịch timeout, tương đương 180.000 đơn phải thử lại. "
           "Chi phí khắc phục ước tính 4,2 tỷ đồng, chưa tính mất doanh thu từ khách rời bỏ. "
           "Đội vận hành bổ sung 2 node trước ngày 15/05 và theo dõi p95 hằng tuần.",
    "STAR": "Tháng 3/2026 hệ thống thanh toán của chúng tôi gặp sự cố quá tải, mục tiêu đặt ra là giữ SLA 99,95%. "
            "Đội 3 kỹ sư đã tách hàng đợi đối soát và bổ sung 2 node trong 6 tuần. "
            "Kết quả: p95 giảm từ 37 giây xuống còn 4 giây, tỷ lệ lỗi từ 1,8% xuống 0,2%.",
    "BAB": "Hiện mỗi tháng đội đối soát phải sửa tay 180.000 đơn, mất 6 giờ công mỗi ngày và sai sót 1,8%. "
           "Sau khi tự động hóa, khối lượng này xuống còn 2.000 đơn, thời gian xử lý còn 20 phút mỗi ngày. "
           "Bước đầu tiên là tách hàng đợi đối soát trong 2 tuần, sau đó mở rộng vào 15/05.",
    "SLA": "Năm 2024, tôi viết một đề xuất 40 trang và không ai đọc hết. "
           "Tôi học được một nguyên tắc: người ra quyết định không đọc để hiểu, họ đọc để quyết. "
           "Bạn hãy thử đưa kết luận lên câu đầu tiên, rồi mới giải thích — việc đầu tiên là cắt trang 1 xuống còn 3 câu.",
}

print("== 7 khung: mẫu đúng phải ĐẠT ==")
tmp = tempfile.mkdtemp()
for fw, text in GOOD.items():
    path = os.path.join(tmp, fw + ".md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    code, out = run("check_framework.py", path, "--framework", fw)
    check(f"{fw} đạt ngưỡng", code == 0, out.strip().splitlines()[-1] if out else "")

print("== alias: WSNW / WHAT-SO-WHAT-NOW-WHAT phải trỏ về WSW ==")
p_wsw = os.path.join(tmp, "WSW.md")
for alias in ("WSNW", "WSWNW", "what-so-what-now-what"):
    code, _ = run("check_framework.py", p_wsw, "--framework", alias)
    check(f"alias {alias}", code == 0)

print("== tự nhận diện: khớp nhất phải là khung của mẫu ==")
code, out = run("check_framework.py", p_wsw)
check("nhận ra WSW", "Khớp nhất: WSW" in out, out.strip().splitlines()[-1] if out else "")

print("== ca âm: bản sáo phải TRƯỢT ở cả 7 khung ==")
slop = os.path.join(ROOT, "benchmarks", "examples", "before-ai-slop.md")
for fw in GOOD:
    code, _ = run("check_framework.py", slop, "--framework", fw)
    check(f"bản sáo trượt {fw}", code == 1)

print("== ca âm: tiêu đề không được tính là câu 1 ==")
title_case = os.path.join(tmp, "title.md")
with open(title_case, "w", encoding="utf-8") as fh:
    fh.write("# Trong bối cảnh hiện nay\n\nTrong bối cảnh hiện nay, chuyển đổi số là ưu tiên.\n")
code, out = run("check_framework.py", title_case, "--framework", PREP := "PREP")
check("mở bài sáo ngữ bị chặn", code == 1, out.strip().splitlines()[-1] if out else "")

print("== scan_ai_voice: sáo phải trượt, bản sạch phải đạt ==")
code, _ = run("scan_ai_voice.py", slop)
check("bản sáo trượt ngưỡng", code == 1)
clean = os.path.join(ROOT, "benchmarks", "examples", "after-expert-prep.md")
code, _ = run("scan_ai_voice.py", clean)
check("bản sạch đạt ngưỡng", code == 0)

print("== verify_facts: tự so phải PASS, khác nguồn phải FAIL ==")
code, _ = run("verify_facts.py", clean, clean)
check("tự so PASS", code == 0)
code, _ = run("verify_facts.py", clean, slop)
check("lệch nguồn FAIL", code == 1)

print("== cases.json: mọi framework phải resolve được ==")
import importlib.util
import json
spec = importlib.util.spec_from_file_location("cf", os.path.join(HERE, "check_framework.py"))
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)
with open(os.path.join(ROOT, "benchmarks", "cases.json"), encoding="utf-8") as fh:
    data = json.load(fh)
cases = data["cases"] if isinstance(data, dict) and "cases" in data else data
unresolved = [c["id"] for c in cases if not cf.resolve(str(c["framework"]))]
check(f"{len(cases)} đề, khung hợp lệ", not unresolved, str(unresolved))

print()
if FAILS:
    print(f"THẤT BẠI: {len(FAILS)} mục — " + "; ".join(FAILS))
    sys.exit(1)
print("TẤT CẢ QUA.")
