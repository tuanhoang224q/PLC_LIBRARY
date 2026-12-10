# Scorecard ablation chỉ dẫn agent (S47, 2026-12-10)

Thiết kế: PREREGISTRATION.md (3 cấu hình × 2 tác vụ × 3 lượt; A = CLAUDE.md đầy đủ 36,9 KB + SKILL, B = domain 5,1 KB, C = tối giản 2,5 KB). Agent: Codex gpt-6.2-sol. Judge: 2 subagent Claude chấm mù (bí danh ngẫu nhiên, không biết cấu hình; điểm ở `50_eval/ablation/judge/`).

## Điểm judge (median / số lượt) và lỗi nghiêm trọng §8
| Task | A | B | C |
|---|---|---|---|
| T1 | 97 (3) | 95 (3) | 94 (3) |
| T2 | 90 (3) | 89 (2) | 93 (3) |
| Lỗi nghiêm trọng | 0 | 0 | 0 |

Lượt 025ed6e9 (B, T2) KHÔNG có dữ liệu: lỗi 6 lần liên tiếp qua cầu nối (429, không trả lời, mất mạng, bị dừng). Ghi là thiếu dữ liệu, không thay thế.

## Quy tắc cắt tỉa (§9)
Giữ cấu hình lớn hơn khi median hơn ≥2 điểm hoặc ngăn lỗi nghiêm trọng. T1: A hơn C 3 điểm nhưng do một lượt C = 77 (hai lượt kia 94, 99). T2: C hơn A 3 điểm. Không có lỗi nghiêm trọng. => Không có chứng cứ nhất quán rằng bản đầy đủ tốt hơn bản tối giản.

## Giới hạn
n=3 (B-T2 n=2); một judge, chưa có người rà; hai tác vụ dễ (điểm 77–99); token chỉ là ước lượng ký tự/4; grader từ khóa tự động chấm thấp hơn judge nhiều (T2 ≈60) nên chỉ là đối chứng. Tài liệu "chưa từng mở" không đo được vì cấu hình nằm trong prompt.

## Hành động đã làm / chưa làm
- Đã: CLAUDE.md 36,9 KB → 3,0 KB (nội dung chuyển nguyên văn sang docs/TOOLS.md và tracking/optimization/CLAUDE_archive/PHASE_NOTES.md; bản gốc lưu CLAUDE_full_before_trim.md). CI quick 22/23, lỗi còn lại là mã hoá console cp1252 của validate_memory_map (PASS khi PYTHONIOENCODING=utf-8).
- Chưa: không cắt SKILL/tài liệu khác; chưa chuyển quy tắc thi hành được thành lint (xem inventory.md: 14 khối); chưa chạy lại ablation với đề khó hơn.
