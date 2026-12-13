# Hướng dẫn dùng kin-studio cho lập trình web

Cài bộ skill một lần, chọn cấu hình phù hợp, rồi giao mục tiêu bằng tiếng Việt cho `kin-studio`. Bạn chỉ cần tra bảng 38 skill khi muốn gọi một chức năng cụ thể.

## 1. Bắt đầu nhanh (Quick Start):

### Kiểm tra công cụ và cài `agy` nếu thiếu

Chạy các lệnh sau trong terminal:

```bash
node --version
npx --version
python3 --version
command -v agy
```

Bộ công cụ cần Node.js/npm và Python từ 3.10. Nếu `command -v agy` không trả về đường dẫn, cài CLI theo [hướng dẫn chính thức của Antigravity](https://antigravity.google/docs/getting-started/). Trên macOS hoặc Linux:

```bash
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

Nếu đã cài nhưng terminal vẫn không nhận lệnh, kiểm tra binary và thêm thư mục mặc định vào PATH của phiên hiện tại:

```bash
ls -l "$HOME/.local/bin/agy"
export PATH="$HOME/.local/bin:$PATH"
agy --version
```

Để giữ PATH sau khi mở terminal mới, thêm dòng `export PATH="$HOME/.local/bin:$PATH"` một lần vào `~/.zshrc` nếu dùng zsh, hoặc `~/.bashrc` nếu dùng bash. Sau đó mở terminal mới. Nếu binary nằm ở nơi khác, dùng thư mục thực tế. Xem [cách xử lý PATH của CLI](https://antigravity.google/docs/cli/troubleshooting/).

Trên Windows, dùng bộ cài và cách cấu hình PATH tương ứng trong hai tài liệu trên; không dùng các lệnh shell của macOS.

### Cài bộ skill vào Global

```bash
npx skills@latest add kienit2407/kin-studio -a antigravity -g --skill '*' --yes
```

Lệnh chọn đủ 38 skill để các tham chiếu giữa các thư mục cùng cấp hoạt động. Sau khi cài, mở phiên Antigravity mới trong dự án web. Với CLI, vào thư mục gốc dự án rồi khởi động:

```bash
agy --model gemini-4-neon-medium
```

Hoàn tất đăng nhập và bước thiết lập đầu tiên nếu CLI yêu cầu. Khi đã đăng nhập, chạy `agy models` trong terminal để kiểm tra các model tài khoản được dùng.

Phân biệt hai phạm vi cài đặt:

| Phạm vi | Dùng cho | Vị trí theo quy ước của bộ skill |
|---|---|---|
| Global | Quy trình và kỹ thuật dùng lại ở nhiều dự án | `~/.agents/skills/` |
| Project | Skill riêng về giao diện, thiết kế hoặc công nghệ của một dự án | `<gốc-dự-án>/.agents/skills/` |

**Không cài cùng một skill ở cả Global và Project.** Nếu đã cài đủ bộ ở Global, không chép lại `kin-studio`, `ui` hoặc những skill có sẵn vào Project. Skill riêng của dự án nên có tên riêng.

Để `npx skills` tạo liên kết cho agent và kiểm tra đường dẫn nó báo. Tùy phiên bản, bạn có thể gặp `~/.gemini/antigravity/skills/`; tài liệu App/CLI hiện hành nêu `~/.gemini/config/skills/` là nơi đọc skill Global. Các đường dẫn này phục vụ việc agent tìm skill; không cần chép bộ skill vào cả ba nơi. Xem [vị trí đọc skill của Antigravity](https://antigravity.google/docs/skills/).

Sau khi cài, mở phiên mới, gõ `/` trong ô chat để mở danh sách lệnh/skill rồi tìm `kin-studio`. Nếu thấy hai mục cùng tên, kiểm tra xem dự án có bản `.agents/skills/kin-studio/` bên cạnh bản Global hay không. Giữ một bản ở phạm vi đã chọn; không xóa cả thư mục skill của dự án vì có thể chứa các skill riêng.

Nếu không thấy skill, mở liên kết vị trí đọc skill ở trên và tìm bảng dành cho App, CLI hoặc IDE bạn đang dùng. So đường dẫn trong bảng với đường dẫn `npx skills` đã báo lúc cài. Nếu không khớp, yêu cầu agent kiểm tra liên kết cài đặt theo hai đường dẫn đó; không chép thêm toàn bộ skill sang mọi nơi.

### Chọn cấu hình ban đầu

Gõ trong ô chat của Antigravity, không gõ trực tiếp vào shell:

```text
/setup-kin-studio budget
```

| Cấu hình | Khi nên dùng | Work: thực hiện và kiểm thử | Review: đánh giá độc lập | Grade: chấm bằng chứng kiểm thử |
|---|---|---|---|---|
| `cheap` | Sửa nhỏ, yêu cầu rõ, ưu tiên tiết kiệm quota | Hydrogen medium | Neon high | Hydrogen high |
| `budget` | Mặc định cho tính năng web và công việc hằng ngày | Neon medium | Neon high | Hydrogen high |
| `budget straightforward` | Việc triển khai đã rõ cách làm nhưng vẫn giữ quy trình review của budget | Hydrogen high | Neon high | Hydrogen high |
| `heavy` | Kiến trúc phức tạp, công việc khó cần Carbon để review | Neon high | Carbon high | Neon high |

`heavy` dành cho Google AI Ultra theo chính sách quota của bộ skill. Đây là quy ước của bộ skill, không phải khẳng định mọi tài khoản Pro đều thiếu Carbon. Kiểm tra quyền truy cập thực tế trước khi chạy. ID đầy đủ và quy tắc chọn model nằm trong [models.md](kin-studio/models.md).

Nếu bỏ đối số của `/setup-kin-studio`, cấu hình mặc định là `budget`. Cấu hình được lưu ở `~/.agents/kin-studio-config.json`. Để chọn riêng cho dự án đang mở:

```text
/setup-kin-studio budget straightforward project
```

File `<gốc-Git>/.agents/kin-studio-config.json` ưu tiên toàn bộ cấu hình Global. Nếu không có cả hai file, bộ skill dùng `budget`. Khi đổi Global mà dự án vẫn giữ mode cũ, kiểm tra file Project; đổi Global không xóa cấu hình Project. Cấu hình lỗi phải được báo, không tự đổi sang model khác.

## 2. Cách dùng hằng ngày (Không cần thuộc 38 skill):

### Giao mục tiêu cho `kin-studio`

Bắt đầu bằng một yêu cầu có mục tiêu, phạm vi và điều kiện hoàn thành:

```text
/kin-studio Thêm bộ lọc trạng thái vào trang đơn hàng. Giữ bộ lọc trên URL, kiểm tra trạng thái tải/rỗng/lỗi và màn hình nhỏ. Chỉ sửa local, chưa commit hay deploy.
```

`kin-studio` điều phối **plan → build → prove → review → merge** theo [workflow.md](kin-studio/workflow.md):

| Bước | Công việc bạn nên thấy |
|---|---|
| plan | Đọc phần code liên quan, chốt yêu cầu và tiêu chí kiểm tra; dùng `/plan` khi cần lập kế hoạch lớn. |
| build | Triển khai đúng phạm vi, kiểm tra trước khi sửa; giao phần việc độc lập khi có lợi. |
| prove | Chạy kiểm tra phù hợp và thử chức năng thực; dùng `/browser` khi chứng minh hành vi giao diện web. |
| review | Nhận đánh giá từ phiên độc lập theo cấu hình Review; Grade chấm bằng chứng kiểm thử cho thay đổi đáng kể. |
| merge | Chỉ merge khi được phép và đủ kiểm tra; yêu cầu chỉ sửa local dừng ở bản diff cùng kết quả xác minh. |

Agent đọc mô tả các skill để chọn skill phù hợp, rồi `kin-studio` chỉ dẫn đọc thêm qua bảng điều phối và [more-skills.md](kin-studio/more-skills.md). Bạn không phải gọi từng skill theo thứ tự. Cơ chế này phụ thuộc vào khả năng nhận diện và đọc skill của agent; không có hook ép chạy cả 38 skill ở mỗi lượt chat. Gọi `/kin-studio` trực tiếp giúp chỉ rõ quy trình bạn muốn dùng.

Với chỉnh sửa ít rủi ro trong 1–2 file, agent có thể tự kiểm tra diff và chạy kiểm tra liên quan. Thay đổi bảo mật, logic skill hoặc yêu cầu review độc lập vẫn phải qua bước thích hợp. Nếu thiếu CLI, quyền model hoặc môi trường chạy, agent phải ghi rõ phần chưa xác minh; kết quả kiểm tra tĩnh không thay thế một lần chạy thực.

Khi cùng bước kiểm tra thất bại sau hai vòng sửa, `escalate` yêu cầu dừng sửa đoán, tổng hợp nguyên nhân và các giả thuyết thất bại. Agent tìm một ý kiến độc lập hoặc đề nghị bạn dùng `/boost`. Không tiếp tục lặp lại cùng cách sửa vô hạn.

### Chọn model ở ô chat chính

Dùng **Gemini 4 Neon, effort medium** làm lựa chọn hằng ngày. Với việc nhỏ, chọn **Gemini 4 Hydrogen, effort medium**. Đây là khuyến nghị sử dụng, không phải cam kết model sẽ tự đổi theo độ lớn của yêu cầu.

Trong App hoặc IDE, chọn model và mức suy nghĩ ở bộ chọn của ô chat. Trong CLI, dùng `/model` để mở bộ chọn, chọn Neon hoặc Hydrogen rồi đặt effort:

```text
/effort medium
```

Hoặc bắt đầu phiên với model cụ thể từ terminal:

```bash
agy --model gemini-4-neon-medium
```

```bash
agy --model gemini-4-hydrogen-medium
```

`/effort` điều khiển mức suy nghĩ của model hiện tại trong CLI. Xem [hướng dẫn effort](https://antigravity.google/docs/cli/commands/effort/) và [cách chọn model](https://antigravity.google/docs/models/).

**`/setup-kin-studio` chỉ đổi cấu hình cho những lần giao việc tiếp theo.** Nó không đổi model của ô chat chính hoặc các agent đã chạy. Ví dụ, bạn có thể chat bằng Hydrogen medium nhưng giữ `budget` cho agent triển khai và review.

Review và chấm điểm độc lập dùng một phiên `agy -p` mới với đúng model của vai trò, không tiếp tục phiên của người viết code. Khi dự án lớn có nhiều module độc lập, `delegate` có thể đề xuất `/swarm` hoặc Orchestrator; cấu hình vai trò trong file không tự cấu hình các vị trí model của Orchestrator.

## 3. Bản đồ tình huống ("Gặp việc này thì gọi skill nào?"):

### Bắt đầu tính năng mới

Gọi `kin-studio` và mô tả kết quả người dùng cần nhận được. Với tính năng lớn, `foresee` tìm phần việc còn thiếu, `production-gaps` kiểm tra lỗi vận hành, `architect` giúp chọn cấu trúc, còn `decision-gate` xử lý lựa chọn công nghệ. Nếu chỉ muốn kế hoạch, nói rõ chưa triển khai; bộ skill có playbook tính năng, refactor và kế hoạch nhiều giai đoạn.

```text
/kin-studio Lập kế hoạch thêm đăng nhập bằng email, gồm xác thực, hết hạn và chống gửi lặp. Chưa sửa code.
```

### Sửa bug khó

Gọi `diagnosing-bugs` với bước tái hiện, kết quả mong đợi và log đã che thông tin nhạy cảm. Skill cần một cách tái hiện có tiêu chí đúng/sai trước khi kết luận nguyên nhân. `implicit-state` hữu ích khi lỗi phụ thuộc thứ tự, thời điểm hoặc môi trường. Dùng `tdd` khi có điểm kiểm thử nhỏ, rõ; nếu kiểm thử không thực tế, nêu cách xác minh thay thế.

```text
/diagnosing-bugs Sau khi đăng xuất rồi đăng nhập lại, trang hồ sơ đôi lúc hiện dữ liệu cũ. Tái hiện trên bản dev, tìm nguyên nhân và kiểm tra chống tái phát.
```

### Refactor code cũ

Gọi `kin-studio`, nêu phần muốn đổi cấu trúc và hành vi phải giữ. Agent theo playbook refactor, giữ bằng chứng tương đương trước/sau, dùng `blast-radius` tìm tác động ngoài diff và `implicit-state` kiểm tra trạng thái ngầm. Code TypeScript dùng thêm `typescript-best-practices`.

```text
/kin-studio Refactor phần gọi API của trang tài khoản. Giữ nguyên API, dữ liệu trả về và hành vi hiển thị; chứng minh trước/sau tương đương.
```

### Chuẩn bị merge/deploy production

Nhờ `kin-studio` kiểm tra nhánh hiện tại. `real-test` kiểm tra chức năng thực, `probe-issue` tìm bất thường so với bản gốc, `security-check` kiểm tra vùng bảo mật bị chạm tới. Với web UI, cần thao tác thật, trạng thái tải/rỗng/lỗi, bàn phím và bằng chứng phù hợp. `ci-release` chỉ dành cho workflow phát hành tùy chọn và chi phí của chúng; không dùng nó để bỏ kiểm tra bắt buộc trước merge.

```text
/kin-studio Kiểm tra nhánh hiện tại để chuẩn bị merge và deploy. Báo lỗi chặn cùng bằng chứng kiểm thử; chưa push, merge hay deploy.
```

Merge và deploy là hai hành động riêng. Bằng chứng trước merge phải bao phủ đúng commit hiện tại; deploy vẫn cần đúng phạm vi được bạn cho phép. Bộ skill không cung cấp một lệnh deploy chung cho mọi nền tảng.

### Tối ưu tốc độ

Gọi `optimize-performance` và chỉ rõ luồng chậm, tải đầu vào cùng giới hạn cần giữ. Agent đo bản gốc, tìm bước tốn thời gian, đổi từng giả thuyết rồi so lại độ đúng và hiệu năng. Nếu chậm ở cài dependency hoặc build giữa nhiều worktree, dùng `build-speed`.

```text
/optimize-performance Trang danh sách sản phẩm tải chậm. Đo API và render trước khi sửa, giữ nguyên kết quả, báo số liệu trước/sau trên cùng dữ liệu.
```

### Đọc lại codebase cũ

Dùng `how` để hiểu luồng chạy và vị trí nên sửa; dùng `why` để tìm lý do từ commit, PR và tài liệu. `recall` khôi phục bối cảnh qua nhiều phiên nếu truy cập được bằng chứng. `ketchup` chỉ tóm tắt tiến độ trong cuộc chat hiện tại. `flow-diagram` vẽ luồng từ code; `harness-handoff` bàn giao việc dở giữa các công cụ, không chuyển được bộ nhớ hay tiến trình đang chạy.

```text
/how Giải thích luồng từ nút Thanh toán đến API và cập nhật đơn hàng; dẫn vị trí code, chưa sửa gì.
```

### Tự tạo/sửa skill

Gọi `kin-skill-creator` để tạo, tách, đổi tên hoặc sửa skill. Kiểm tra trùng chức năng trước, giữ `name` khớp thư mục và kiểm tra liên kết. Đặt skill riêng về UI/stack của dự án ở Project; quy trình dùng lại nhiều dự án ở Global. `kin-self-improve` phân tích các file export bạn cung cấp để đề xuất cải thiện, không tự suy ra toàn bộ lịch sử sử dụng.

```text
/kin-skill-creator Tạo skill kiểm tra form React riêng cho dự án này ở .agents/skills/react-form-check; kiểm tra trùng chức năng trước và không cài Global.
```

## 4. Bảng tra cứu nhanh đầy đủ 38 skill:

`Core?` lấy trực tiếp từ [core.txt](core.txt): 17 skill có, 21 skill không. Core là nhóm quy trình chính, không có nghĩa 21 skill còn lại không được tự chọn. Các liên kết ở cột đầu mở YAML frontmatter và hướng dẫn gốc.

Trong cột kích hoạt, "Tự động" nghĩa agent đọc skill khi điều kiện phù hợp, không phải mọi lượt đều chạy. "Trực tiếp" là cách bạn chủ động yêu cầu chức năng; nhiều skill vẫn được agent nhận diện từ câu nói thường. Gõ các ví dụ `/tên-skill ...` trong chat Antigravity, không gõ vào shell. Nếu phiên chưa nhận slash command, mở phiên mới rồi yêu cầu đọc skill theo tên.

### Điều phối, cấu hình và quyết định: 8 skill

| Tên skill | Core? | Công dụng ngắn gọn (1 dòng) | Cách kích hoạt |
|---|---|---|---|
| [`kin-studio`](kin-studio/SKILL.md) | Có | Điều phối thay đổi code qua kế hoạch, triển khai, xác minh, review và merge được phép. | Nên gọi đầu việc: `/kin-studio Thêm bộ lọc đơn hàng; chỉ sửa local.` |
| [`setup-kin-studio`](setup-kin-studio/SKILL.md) | Có | Lưu mode và mapping Work/Review/Grade cho các lần giao việc tiếp theo. | Trực tiếp: `/setup-kin-studio budget` |
| [`foresee`](foresee/SKILL.md) | Có | Tìm trường hợp biên, phần việc còn thiếu và lựa chọn dài hạn trước việc lớn. | Tự động khi lập kế hoạch lớn; có thể gọi `/foresee Đánh giá ý tưởng trang đặt lịch; chưa triển khai.` |
| [`production-gaps`](production-gaps/SKILL.md) | Có | Phát hiện lỗ hổng vận hành và xác định cách bảo vệ, kiểm tra cho từng rủi ro. | Tự động khi thay đổi có rủi ro; `/production-gaps Kiểm tra kế hoạch đổi quyền truy cập.` |
| [`architect`](architect/SKILL.md) | Không | Khảo sát hệ thống, so hai cấu trúc rồi chọn kiểu dữ liệu và ranh giới module. | Nên gọi khi cần thiết kế: `/architect Thiết kế module thông báo trước khi viết code.` |
| [`decision-gate`](decision-gate/SKILL.md) | Có | Chọn phương án bằng tài liệu và thử nghiệm; hỏi khi quyết định khó đảo ngược còn thiếu bằng chứng. | Tự động khi cần lựa chọn lớn; `/decision-gate So sánh hai cách phân trang cho API này.` |
| [`deep-question`](deep-question/SKILL.md) | Không | Tách bước thu thập bằng chứng và bước tư vấn độc lập cho câu hỏi nhiều đánh đổi. | Tự động khi câu hỏi cần phán đoán; `/deep-question Có nên tách dịch vụ gửi email không?` |
| [`in-your-own-words`](in-your-own-words/SKILL.md) | Không | Diễn đạt lại mục tiêu và vấn đề trong 2–3 câu để xác nhận cách hiểu. | Tự động khi yêu cầu mơ hồ; `/in-your-own-words Nhắc lại mục tiêu của thay đổi vừa trao đổi.` |

### Viết code, gỡ lỗi và giữ hành vi: 8 skill

| Tên skill | Core? | Công dụng ngắn gọn (1 dòng) | Cách kích hoạt |
|---|---|---|---|
| [`diagnosing-bugs`](diagnosing-bugs/SKILL.md) | Không | Tạo vòng tái hiện đúng/sai, thu nhỏ ca lỗi, kiểm chứng giả thuyết rồi sửa nguyên nhân. | Trực tiếp hoặc khi phát hiện bug: `/diagnosing-bugs Tìm nguyên nhân form gửi hai request.` |
| [`fix-loop`](fix-loop/SKILL.md) | Không | Kiểm tra hợp đồng, môi trường và cách tái hiện trước khi sửa để giảm vòng sửa lại. | Tự động trước sửa code/cơ chế mới; `/fix-loop Kiểm tra trước khi sửa luồng lưu hồ sơ.` |
| [`tdd`](tdd/SKILL.md) | Không | Viết kiểm thử thất bại trước rồi sửa bug khi có đường kiểm thử phù hợp. | Gọi khi muốn TDD hoặc có ca nhỏ rõ: `/tdd Viết test tái hiện lỗi tính tổng rồi sửa.` |
| [`implicit-state`](implicit-state/SKILL.md) | Có | Tìm phụ thuộc ngầm vào thứ tự, thời gian, môi trường hoặc trạng thái dùng chung. | Tự động khi review hoặc lỗi theo thời điểm; `/implicit-state Kiểm tra cache và thứ tự khởi tạo.` |
| [`blast-radius`](blast-radius/SKILL.md) | Không | Tìm nguy cơ ngoài diff, lần theo nơi tiêu thụ dữ liệu và chứng minh giả định an toàn. | Tự động khi kiểm tra tác động; `/blast-radius Đổi tên trường API này ảnh hưởng chỗ nào?` |
| [`typescript-best-practices`](typescript-best-practices/SKILL.md) | Không | Kiểm tra mô hình kiểu, xác thực dữ liệu ở biên và cách thu hẹp kiểu TypeScript. | Tự nhận diện khi đọc/sửa `.ts`, `.tsx`; `/typescript-best-practices Rà kiểu của phản hồi API.` |
| [`ui`](ui/SKILL.md) | Không | Thiết kế và kiểm tra giao diện, các trạng thái, bàn phím, backend và độ ổn định bố cục. | Tự nhận diện khi đổi phần người dùng nhìn thấy; `/ui Kiểm tra form đăng ký trên mobile và desktop.` |
| [`escalate`](escalate/SKILL.md) | Có | Dừng vòng sửa bế tắc, xem lại nguyên nhân và lấy tư vấn mới hoặc đề nghị `/boost`. | Tự động khi chạm điều kiện dừng; `/escalate Hai vòng sửa lỗi này vẫn thất bại; dừng sửa đoán.` |

### Xác minh, bảo mật và phát hành: 4 skill

| Tên skill | Core? | Công dụng ngắn gọn (1 dòng) | Cách kích hoạt |
|---|---|---|---|
| [`real-test`](real-test/SKILL.md) | Có | Chạy đúng sản phẩm người dùng dùng và chấm bằng chứng độc lập cho thay đổi đáng kể. | Tự động trước kết luận hoàn thành/merge; `/real-test Xác minh luồng đổi mật khẩu trên bản dev.` |
| [`probe-issue`](probe-issue/SKILL.md) | Có | So sản phẩm đã đổi với bản gốc để phát hiện bất thường đúng/sai, tốc độ, tài nguyên hoặc UI. | Tự động với thay đổi chạy thực; `/probe-issue So nhánh hiện tại với main ở luồng tìm kiếm.` |
| [`security-check`](security-check/SKILL.md) | Có | Thử các tình huống tấn công ở phần bị chạm tới trong môi trường kiểm thử của bạn. | Tự động khi đụng auth/quyền/input/secrets; `/security-check Kiểm tra API đổi email trên môi trường test.` |
| [`ci-release`](ci-release/SKILL.md) | Không | Tối ưu workflow phát hành tùy chọn và chi phí, giữ nguyên kiểm tra bắt buộc và hợp đồng phát hành. | Nên gọi khi sửa CI phát hành: `/ci-release Rà workflow phát hành và chi phí; giữ required checks.` |

### Hiệu năng và tổ chức công việc: 6 skill

| Tên skill | Core? | Công dụng ngắn gọn (1 dòng) | Cách kích hoạt |
|---|---|---|---|
| [`optimize-performance`](optimize-performance/SKILL.md) | Có | Đo bản gốc, tìm điểm tốn tài nguyên và chứng minh cải thiện mà vẫn giữ độ đúng. | Tự động cho yêu cầu tốc độ/chi phí; `/optimize-performance Đo và giảm độ trễ API tìm kiếm.` |
| [`build-speed`](build-speed/SKILL.md) | Không | Giảm cài đặt/build lặp giữa worktree bằng cache phù hợp và kiểm tra truy cập đồng thời. | Khi build/cài đặt giữa worktree chậm; `/build-speed Giảm thời gian cài dependency cho worktree mới.` |
| [`delegate`](delegate/SKILL.md) | Có | Giao việc có phạm vi qua `agy -p`, chọn đúng vai trò và kiểm tra kết quả nhận về. | Tự động khi cần giao việc/review độc lập; `/delegate Review diff bằng phiên mới, chỉ đọc.` |
| [`long-task`](long-task/SKILL.md) | Có | Theo dõi một tiến trình dài đến khi có mã thoát thật, tránh chạy lặp khi công cụ hết thời gian chờ. | Tự động khi chờ build/test/agent; `/long-task Chạy bản build này một lần và báo kết quả khi kết thúc.` |
| [`bare-repo-worktree`](bare-repo-worktree/SKILL.md) | Không | Quản lý workspace Git bare ẩn và các worktree; chỉ chuyển clone thường khi được yêu cầu. | Nên gọi rõ thao tác: `/bare-repo-worktree Liệt kê các worktree hiện có; chưa chuyển đổi cấu trúc.` |
| [`show-me-your-work`](show-me-your-work/SKILL.md) | Không | Ghi nhật ký quyết định TSV kèm lý do và bằng chứng cho công việc dài/nhiều giai đoạn. | Tự động khi cần nhật ký cho việc dài; `/show-me-your-work Ghi các quyết định trong đợt nâng cấp này.` |

### Hiểu dự án, khôi phục bối cảnh và bàn giao: 6 skill

| Tên skill | Core? | Công dụng ngắn gọn (1 dòng) | Cách kích hoạt |
|---|---|---|---|
| [`how`](how/SKILL.md) | Không | Giải thích kiến trúc, luồng chạy và vị trí nên sửa bằng trích dẫn code. | Trực tiếp hoặc khi hỏi cách hoạt động: `/how Luồng đăng nhập đi qua những module nào?` |
| [`why`](why/SKILL.md) | Không | Giải thích lý do thiết kế từ commit, PR và tài liệu, đánh dấu phần suy luận hoặc thiếu bằng chứng. | Trực tiếp hoặc khi hỏi lý do: `/why Vì sao dự án chọn lưu phiên trong Redis?` |
| [`recall`](recall/SKILL.md) | Không | Khôi phục bối cảnh qua lịch sử được truy cập và đối chiếu trạng thái code/PR hiện tại. | Khi quay lại việc cũ; `/recall Nhắc lại việc làm trang thanh toán trong 7 ngày gần đây.` |
| [`ketchup`](ketchup/SKILL.md) | Không | Tóm tắt thay đổi trong cuộc chat từ tin nhắn trước và những quyết định đang chờ bạn. | Nên gọi khi cần tiến độ hiện tại: `/ketchup Tóm tắt tiến độ và việc đang cần tôi quyết định.` |
| [`harness-handoff`](harness-handoff/SKILL.md) | Không | Ghi hoặc tiếp nhận bàn giao việc dở, kiểm tra worktree và quyền sở hữu công việc trước khi tiếp tục. | Trực tiếp: `/harness-handoff Chỉ tạo bản bàn giao cho phiên sau, chưa tiếp tục triển khai.` |
| [`flow-diagram`](flow-diagram/SKILL.md) | Có | Vẽ Mermaid từ code, gồm luồng thành công, nhánh lỗi và chú giải vị trí code. | Tự động khi cần sơ đồ luồng; `/flow-diagram Vẽ luồng đặt hàng và các nhánh thanh toán lỗi.` |

### Tài liệu, bài học và phát triển skill: 6 skill

| Tên skill | Core? | Công dụng ngắn gọn (1 dòng) | Cách kích hoạt |
|---|---|---|---|
| [`write-for-human`](write-for-human/SKILL.md) | Không | Viết lại tài liệu, báo cáo và thông điệp cho đúng người đọc, ngôn ngữ và hành động tiếp theo. | Tự động khi viết văn bản cho người đọc; `/write-for-human Viết hướng dẫn chạy dự án bằng tiếng Việt.` |
| [`unslop`](unslop/SKILL.md) | Có | Gỡ câu sáo, từ mơ hồ và kiểu diễn đạt AI mà vẫn giữ ý nghĩa, giọng văn và sự thật. | Tự động khi chỉnh văn bản; `/unslop Viết gọn đoạn mô tả PR này, giữ đủ dữ kiện.` |
| [`perfect-docs`](perfect-docs/SKILL.md) | Không | Tổ chức hoặc kiểm tra website tài liệu thư viện, độ phủ nội dung, ví dụ và liên kết. | Nên gọi cho hệ thống tài liệu: `/perfect-docs Rà cấu trúc website tài liệu của thư viện này.` |
| [`kin-skill-creator`](kin-skill-creator/SKILL.md) | Có | Tạo/sửa/tách/đổi tên skill, kiểm tra trùng chức năng, frontmatter, liên kết và phạm vi cài. | Tự động khi đổi skill; `/kin-skill-creator Tạo skill kiểm tra form riêng cho dự án.` |
| [`kin-self-improve`](kin-self-improve/SKILL.md) | Không | Thống kê tham chiếu skill và suy luận nhóm góp ý từ các file export Antigravity được cung cấp. | Nên gọi kèm đường dẫn export: `/kin-self-improve Phân tích các file export trong /tmp/agy-exports; chỉ đề xuất.` |
| [`session-retro`](session-retro/SKILL.md) | Có | Tra bài học cũ và ghi nguyên nhân/cách tránh lặp sau góp ý hoặc nhiều vòng thất bại. | Tự động đầu việc, khi bị sửa và trước lần kiểm thử thực; `/session-retro Ghi lại cách tránh lỗi môi trường vừa sửa.` |

`kin-self-improve` chỉ kết luận trong phạm vi export đã cung cấp. Export đầu ra thông thường có thể không có tin nhắn người dùng; thiếu dữ liệu đó thì không được khẳng định đã phân tích đầy đủ các góp ý. `recall` và `harness-handoff` cũng cần bằng chứng lịch sử thực sự truy cập được.

## 5. 10 câu lệnh mẫu thực chiến (Cheat Sheet):

Dán từng khối vào ô chat Antigravity sau khi mở đúng dự án. Đổi tên trang, module hoặc nhánh cho khớp code của bạn. Các mẫu giới hạn công việc ở local, hoặc chỉ lập kế hoạch, để bạn chủ động chọn thời điểm xuất bản.

1. Lập kế hoạch tính năng trước khi viết code.

   ```text
   /kin-studio Lập kế hoạch thêm bộ lọc đơn hàng theo trạng thái và ngày. Nêu file cần sửa, trường hợp biên và cách kiểm thử; chưa triển khai.
   ```

2. Triển khai một giao diện web có đầy đủ trạng thái.

   ```text
   /kin-studio Thêm form chỉnh sửa hồ sơ theo cấu trúc hiện tại. Kiểm tra tải/rỗng/lỗi, gửi lặp, bàn phím và màn hình nhỏ; dùng /browser để xác minh. Chỉ sửa local.
   ```

3. Tái hiện và sửa bug gửi request lặp.

   ```text
   /diagnosing-bugs Nút Lưu đôi lúc gửi hai request. Tái hiện trên bản dev, chứng minh nguyên nhân, sửa nhỏ nhất và kiểm tra chống tái phát; chưa commit.
   ```

4. Refactor nhưng giữ nguyên hợp đồng.

   ```text
   /kin-studio Refactor module gọi API tài khoản để giảm lặp. Giữ nguyên API và hành vi, ghi bằng chứng tương đương trước/sau; chỉ sửa local.
   ```

5. Review độc lập trước khi merge.

   ```text
   /kin-studio Review diff hiện tại bằng phiên độc lập. Kiểm tra độ đúng, bảo mật và nguy cơ hồi quy, báo file/dòng cùng bằng chứng; chưa push hay merge.
   ```

6. Kiểm tra mức sẵn sàng production.

   ```text
   /production-gaps Rà kế hoạch phát hành luồng thanh toán: quyền truy cập, gửi lặp, timeout, lỗi giữa chừng và rollback. Báo điểm còn thiếu và cách kiểm chứng; chưa deploy.
   ```

7. Tối ưu bằng số liệu.

   ```text
   /optimize-performance Đo API tìm kiếm trên cùng bộ dữ liệu, tìm bước chậm nhất rồi tối ưu. Giữ nguyên kết quả, báo độ trễ và tài nguyên trước/sau; chỉ sửa local.
   ```

8. Hiểu codebase trước khi nhận việc.

   ```text
   /how Giải thích luồng đăng nhập từ giao diện đến API và cơ sở dữ liệu. Dẫn file/dòng, nêu nơi nên sửa nếu thêm đăng nhập Google; không đổi code.
   ```

9. Tạo skill riêng của dự án.

   ```text
   /kin-skill-creator Tạo skill react-form-check ở .agents/skills/ cho dự án này. Kiểm tra trùng chức năng, tên frontmatter và liên kết; không cài Global, chưa commit.
   ```

10. Khôi phục tiến độ sau khi rời máy.

    ```text
    /ketchup Tóm tắt những gì đã thay đổi trong cuộc chat này, phần đã kiểm chứng, phần đang chờ và quyết định tôi cần đưa ra. Không sửa code hay chạy thêm tác vụ.
    ```
