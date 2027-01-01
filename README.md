# drscout-lab

Census kiểm chứng các tuyên bố trong abstract của **Dr. Scout:
Teaching Self-Evolving Search Agents Where to Search Next** (Wang,
Zhou, Wu, Li, Fan — arXiv:2612.42089, nộp 25/12/2026).

Abstract tuyên bố: framework tự tiến hóa xây câu hỏi trực tiếp từ văn
bản Wikipedia thô, huấn luyện solver bằng RL để tự tìm bằng chứng; khi
thất bại, solver "scouting" — quay lại lịch sử tìm kiếm, đề xuất nhiều
truy vấn thay thế và khám phá từng nhánh tách biệt; nhánh thành công
cho demonstration không cần giáo viên, nhánh đúng/sai huấn luyện một
verifier dùng lúc test. Greedy Dr. Scout hơn agent tự tiến hóa gần đây
Dr. Free trung bình **2,0 điểm exact-match** trên **bốn backbone
chung**, gain tập trung ở câu multi-hop. Verifier chọn câu cần xem lại
và đáp án trả về, cộng thêm trung bình **2,4 điểm** trên **cả sáu
backbone**.

Abstract không in: điểm exact-match tuyệt đối của bất kỳ phía nào, tên
benchmark, n câu hỏi, tên backbone, gain từng backbone, tỉ lệ câu
multi-hop hay gain riêng của nhóm đó, CI/seed, chi phí tính toán của
scouting lúc huấn luyện và verifier lúc test (tỉ lệ câu bị xem lại,
số nhánh), hay cách chuẩn hóa đáp án cho exact-match. Lab này không
chạy hệ gốc; nó tính chính xác (bằng `Fraction`, thư viện chuẩn
thuần) những gì các con số trên cho phép và không cho phép kết luận.

## Phát hiện chính

1. **Mean +2,0 trên 4 backbone che được backbone tệ.** Gain
   (8, 0, 0, 0), (5, 5, −1, −1) và thậm chí (11, −1, −1, −1) — ba
   backbone thua Dr. Free — đều cho mean đúng +2,0. Ba backbone +5 mỗi
   cái vẫn tương thích backbone còn lại −7. Abstract không nói gain
   từng backbone, nên "hơn trên trung bình" không suy ra "hơn ở mọi
   backbone" hay "hơn ở đa số backbone".
2. **Ngay cả thắng cả 4 backbone cũng chưa qua sign test 5%.** 4/4
   thắng cho p một phía 1/16 = 6,25%; 3/4 là 5/16 = 31,25%. Với
   verifier, 6/6 thắng cho p = 1/64 = 1,56%, nhưng 5/6 đã là
   7/64 = 10,94%. Số backbone thắng thật không được in, và backbone
   không phải mẫu độc lập hoàn toàn (cùng benchmark, cùng câu hỏi).
3. **Hai headline hai mẫu số khác nhau — không cộng thành +4,4
   được.** +2,0 đo trên 4 backbone chung với Dr. Free, +2,4 đo trên
   6 backbone. Nếu 2 backbone ngoài tập chung mỗi cái gain +7,2 từ
   verifier, mean verifier trên đúng 4 backbone chung là 0,00; nếu
   chúng gain −2,4 mỗi cái, mean trên 4 backbone chung là +4,80; nếu
   gain 0, mean chung là +3,60. Abstract không cho biết verifier cộng
   bao nhiêu trên chính tập đã đo +2,0, nên tổng gain so với Dr. Free
   trên bất kỳ tập backbone nào đều không suy ra được. Tỉ lệ danh
   nghĩa 2,4/2,0 = 1,20, dưới làm tròn một chữ số thập phân nằm trong
   [1,146; 1,256).
4. **"Tập trung ở multi-hop" không có tỉ lệ câu.** Gain tổng +2,0 =
   f·g_multi-hop + (1−f)·g_còn-lại. Nếu multi-hop chiếm 25% câu và
   phần còn lại gain 0, gain multi-hop là +8,0 điểm; chiếm 10% thì
   +20,0 điểm. Nếu phần còn lại *mất* 1 điểm, hai con số thành +11,0
   và +29,0. Không in f và gain từng nhóm thì không biết phương pháp
   mạnh ở multi-hop đến đâu, hay có đánh đổi ở câu thường không.
5. **+2,0 điểm không neo baseline.** Cắt lỗi exact-match còn lại là
   2/(100−b): baseline EM 20 → cắt 2,50% lỗi; 50 → 4,00%; 80 →
   10,00%; 90 → 20,00% — chênh 8 lần giữa hai đầu mà abstract không
   cho biết đang ở đâu. Verifier +2,4 tương ứng 3,00% / 4,80% /
   12,00% / 24,00%.
6. **n và chi phí đều trống.** Để tách chênh 2,0 điểm khỏi 0 ở
   z = 1,96 theo McNemar cần khoảng 480 / 960 / 1.921 câu mỗi
   backbone khi tỉ lệ câu discordant là 5% / 10% / 20% (verifier 2,4
   điểm: 333 / 667 / 1.334). n thật, CI và số seed không in. Verifier
   xem lại một phần câu hỏi nên chi phí suy luận tăng theo tỉ lệ xem
   lại — xem lại 25% / 50% / 100% câu (mỗi câu một lượt tìm kiếm thêm
   tương đương) là chi phí ×1,25 / ×1,50 / ×2,00, tức 9,60 / 4,80 /
   2,40 điểm trên mỗi 100% chi phí tăng thêm; tỉ lệ xem lại và số
   nhánh scouting không in, nên không so được với cách tiêu cùng ngân
   sách tính toán khác (ví dụ lấy mẫu nhiều đáp án rồi bỏ phiếu).

## Chạy

```bash
python3 -m unittest test_drscout_lab -v   # 21 test
python3 benchmark.py                      # 6 bảng census
```

## English summary

A claim census of the Dr. Scout abstract (arXiv:2612.42089): greedy
+2.0 exact-match points over Dr. Free averaged across four shared
backbones, verifier +2.4 points averaged across six backbones, with no
absolute scores, benchmark names, question counts, per-backbone gains,
multi-hop share, CIs, or compute costs in the abstract. Exact
`Fraction` arithmetic shows: the +2.0 mean is compatible with three of
four backbones losing; even 4/4 wins give a one-sided sign-test
p = 1/16; the two headlines use different backbone sets so they cannot
be added into +4.4 (the verifier mean on the shared four could be
0.00 to +4.80 depending on the other two); "concentrated on multi-hop"
implies +8 to +29 multi-hop points depending on the unreported share
and the rest; +2.0 points cuts remaining EM error by 2.5% at baseline
20 but 20% at baseline 90; and separating a 2.0-point paired difference
needs roughly 480–1,921 questions per backbone depending on the
discordant share, while the verifier's revisit rate — hence its
inference cost — is unreported.
