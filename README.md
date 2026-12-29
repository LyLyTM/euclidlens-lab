# euclidlens-lab

Mô hình đồ chơi chính xác (exact toy models) quanh các con số headline
của catalogue thấu kính hấp dẫn mạnh Euclid DR1: điều các con số trong
abstract tự nó hàm ý, và điều chúng chưa nói.

**English summary:** Exact, standard-library-only toy models around the
headline numbers of arXiv:2612.39596 ("Strongly Lensed Images in Galaxy
Clusters from Euclid DR1: A Gold Sample for High-Precision Lens
Modelling"): 1,051 strong-lens candidates from 33,101 cluster fields
(451 galaxy-scale, 429 compact and 171 extended cluster-scale), 586
(55.8%) potentially new, Grade A 719 / Grade B 332 from six experts,
and recovery of 26/31 Euclid Q1 systems with P_lens ≥ 0.8 including all
14 secure systems. This lab derives what those numbers alone imply —
the recovery rate inside the 0.8 ≤ P_lens < 1 band, how much a 14/14
score actually proves, Fréchet bounds on the unstated cross-tabs, and
completeness-correction sensitivity — labelling every extra assumption
as a toy scenario. No MLLM search, expert grading or lens modelling
from the paper is reproduced.

## Nguồn số liệu

Chỉ đọc abstract của arXiv:2612.39596, "Strongly Lensed Images in Galaxy
Clusters from Euclid DR1: A Gold Sample for High-Precision Lens
Modelling" (Xianghao Ma, Ran Li, Xiaoyue Cao, Yicheng Lai, Dingfeng
Huang, Zheng Fang, Xu Huang, Rui Li, Yunlong Yin, nộp 23/12/2026).
Abstract không nêu số trường qua từng giai đoạn lọc MLLM, bảng chéo
lớp × grade × mới/cũ, mức đồng thuận giữa 6 chuyên gia, hay độ thuần
(purity) của mẫu — mọi chỗ cần các thứ đó đều là kịch bản đồ chơi ghi rõ.

## Phát hiện chính

- **Năng suất**: 1.051/33.101 ≈ 3,18% trường có ứng viên, tức 1 ứng viên
  mỗi 31,49 trường, 31,75 ứng viên/1.000 trường (đồ chơi Poisson:
  sd ≈ 0,98/1.000 trường). Lớp cluster-scale chiếm đa số 600/1.051 ≈
  57,09% (compact 40,82%, extended 16,27%), galaxy-scale 42,91%.
- **Mới và grade**: 586/1.051 = 55,76% làm tròn đúng 55,8% của abstract;
  đã biết trước 465. Grade A 719 (68,41%), B 332 (31,59%) — tổng đúng
  1.051 nên tập được chấm chính là tập ứng viên; nếu cả 6 chuyên gia
  chấm mọi trường giữ lại thì 6.306 lượt chấm đứng sau hai con số này.
- **Thu hồi Q1 tách theo dải xác suất**: headline 26/31 = 83,87% (làm
  tròn 83,9%) che một cấu trúc rõ: 14 hệ chắc chắn (P_lens = 1) thu hồi
  đủ 14/14, nên cả 5 hệ sót đều nằm trong dải 0,8 ≤ P_lens < 1, nơi tỉ
  lệ thu hồi chỉ 12/17 ≈ 70,59%. Nếu 5 chỗ sót đặt ngẫu nhiên trong 31
  hệ, xác suất cả 5 rơi vào dải 17 hệ là 884/24.273 ≈ 3,64% — độ hoàn
  thiện giảm đúng ở nơi P_lens chưa chắc chắn, không phải sót đều.
- **14/14 chứng minh được bao nhiêu**: cận dưới chính xác 95% cho tỉ lệ
  thu hồi hệ chắc chắn là 0,05^(1/14) ≈ 80,74%, rule-of-three cho cận
  trên tỉ lệ sót 3/14 ≈ 21,43%. Wilson đồ chơi: tổng [67,37%; 92,91%],
  dải 0,8–1 [46,87%; 86,72%]. Phân biệt 83,9% khỏi 70% ở power 80% cần
  ~144 hệ/nhóm — mẫu Q1 hiện có nhỏ hơn nhiều, nên con số thu hồi là
  chỉ dấu, chưa phải đo chính xác.
- **Bảng chéo không suy ngược được**: chỉ từ các biên, số ứng viên vừa
  mới vừa Grade A nằm trong [254, 586] — ít nhất 254/586 ≈ 43,3% ứng
  viên mới là Grade A, nhưng có thể tới 100%. Galaxy-scale ∩ Grade A
  ∈ [119, 451]; extended ∩ Grade A ∈ [0, 171] hoàn toàn không thông
  tin. Muốn biết chất lượng của phần "mới" phải có bảng chéo gốc.
- **Hiệu chỉnh độ hoàn thiện (đồ chơi)**: nếu tỉ lệ thu hồi Q1 áp cho
  toàn bộ cuộc tìm, số ứng viên thật ≈ 1.051/(26/31) ≈ 1.253, tức sót
  ~202; độ nhạy: thu hồi 70% → ~1.501 (sót ~450), 90% → ~1.168 (sót
  ~117). Abstract không tuyên bố phép áp này — bảng độ nhạy cho thấy
  kết luận phụ thuộc mạnh vào giả định.
- **Đồ chơi P_lens**: nếu 17 hệ trong dải có P_lens đều trên [0,8; 1]
  thì số hệ thật kỳ vọng trong 31 là 14 + 17×0,9 = 29,3 — tức ~1,7 hệ
  trong mẫu chuẩn có thể không phải thấu kính thật, và "sót 5" so với
  mẫu chuẩn không đồng nghĩa sót 5 hệ thật.

## v0.2 — suy luận chính xác, đồng thuận và độ thuần (đồ chơi ghi rõ)

- **Fisher chính xác** hệ chắc chắn 14/14 vs dải 12/17: một phía
  p = 884/24.273 ≈ 3,64%, hai phía p = 130/2.697 ≈ 4,82% — chênh lệch
  thu hồi theo dải P_lens vừa đủ qua ngưỡng 5% hai phía, không dư dả.
- **Clopper–Pearson** rộng hơn Wilson ở mọi dải: tổng [66,27; 94,55]%,
  dải [44,04; 89,69]%, hệ chắc chắn [76,84; 100]% (cận hai phía thấp
  hơn cận một phía 80,74% của v0.1). Hậu nghiệm tiên nghiệm đều: trung
  bình 9/11 ≈ 81,82% (tổng), 13/19 ≈ 68,42% (dải), 15/16 = 93,75%
  (chắc chắn); P(thu hồi > 90%) lần lượt 9,44% / 0,64% / 79,41% —
  ngay cả 14/14 cũng chỉ cho ~4/5 xác suất vượt 90%. Muốn cận dưới
  95% của điểm tuyệt đối vượt 90% cần 29 hệ liên tiếp thu hồi đủ,
  vượt 95% cần 59. Hiệu chỉnh độ hoàn thiện tại trung bình hậu nghiệm
  cho ~1.285 ứng viên thật thay vì ~1.253 tại ước lượng điểm.
- **Đồng thuận chuyên gia không nhận diện được**: tỉ lệ Grade A
  68,41% tương thích cả hai cực — đồng thuận tuyệt đối (mọi lượt chấm
  nhất trí, đồng thuận cặp 100%) và bỏ phiếu độc lập đa số nghiêm ngặt
  với q ≈ 0,6686 (đồng thuận cặp chỉ 55,68%, nhất trí 9,06%). Abstract
  không nêu đồng thuận nên không biết 6 chuyên gia nằm đâu giữa hai
  cực. Khối lượng chấm đồ chơi: 6.306 lượt ở 1/2/5 phút mỗi lượt là
  105,1/210,2/525,5 giờ tổng, 17,5/35,0/87,6 giờ mỗi chuyên gia.
- **Độ thuần và theo dõi tiếp (đồ chơi)**: nếu độ thuần A = 95%,
  B = 50% thì ~166 thấu kính thật nằm ở Grade B — 19,55% tổng số thật
  — và mở rộng theo dõi từ A sang A+B tốn đúng 2 ứng viên B xét mỗi
  thấu kính thật thêm; B = 70% thì phần thật ở B là 25,39% với 1,43
  ứng viên/thấu kính thêm. Bỏ qua Grade B là bỏ qua khoảng một phần
  năm tới một phần tư mẫu thật trong các kịch bản này.
- **Bội số ứng viên mỗi trường (đồ chơi Poisson)**: với mật độ quan
  sát, kỳ vọng ~1.034,5 trường có ứng viên và ~16,3 trường có ≥2 ứng
  viên — số headline không cho biết có trường nào chứa hai ứng viên
  hay không, chênh lệch ứng viên/trường ở mức ~1,6%.

## Chạy

```bash
python3 -m benchmarks.bench
python3 -m unittest discover -s tests -v
```

Thư viện chuẩn thuần, số học chính xác bằng `fractions.Fraction`.

## Giới hạn

Chỉ abstract; không tái lập tìm kiếm MLLM hai giai đoạn, chấm điểm của
6 chuyên gia, hay mô hình thấu kính của bài gốc. Wilson, Poisson,
P_lens đều, hiệu chỉnh độ hoàn thiện và cỡ mẫu đều là đồ chơi ghi rõ
giả định. v0.2 dự kiến đọc toàn văn: số trường qua từng giai đoạn lọc,
bảng chéo lớp × grade × mới/cũ, đồng thuận chuyên gia và độ thuần ước
lượng gốc đối chiếu.
