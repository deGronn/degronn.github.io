# デザイン仕様

全ページ（`index.html`、`ja/index.html`、`404.html`）と全部品に適用するルールです。値はすべて `style.css` の先頭にある変数（トークン）で定義しています。

## 優先順位

1. ユーザビリティとアクセシビリティ
2. Apple Human Interface Guidelines（HIG）
3. HIG に数値がない項目は、ほかの5つのシステムで共通する値

HIG は余白の段階やWebのグリッドを数値で定めていないため、そこを 3 で補っています。

## 比較と採用した値

| 項目 | Apple HIG | Material 3 | Fluent 2 | Carbon | Atlassian | Ant Design | 採用 |
|---|---|---|---|---|---|---|---|
| 余白の基準 | 数値なし（一貫性を要求） | 8dp（細部は4dp） | 4px | 2・4・8の倍数 | 8px | 8px | 8px、細部のみ4px |
| 本文サイズ | 17pt（最小11pt） | 16 | 14 | 14 / 16 | 14 / 16 | 14 | 17px（最小13px） |
| 文字のコントラスト | 4.5:1以上、小さい文字は7:1が目標 | 未取得 | 4.5:1以上 | 未確認 | 未確認 | 本文7:1以上 | 7:1以上 |
| 操作部分の大きさ | 44×44pt | 未取得 | Web 44×44 | 未確認 | 未確認 | 未確認 | 44×44px以上 |
| グリッド | 数値なし（Web） | 未取得 | 12列が一般的 | 4 / 8 / 16列 | 未取得 | 24列 | 12列相当を1・2・3分割 |
| 列の間隔 | 数値なし（Web） | 未取得 | 数値なし | 32 | 未取得 | 16+8n | 24px |
| 画面幅の区切り | サイズクラス | 600 / 840 / 1200 / 1600 | 480 / 640 / 1024 ほか | 672 / 1056 ほか | 未取得 | 576 / 768 / 992 ほか | 600 / 840 |

「未取得」は公式ページから本文を取り出せなかった項目、「未確認」は読んだページに記載がなかった項目です。

## 余白

使ってよい値はこの9つだけです。中間の値を足しません。

| 変数 | 値 | 用途 |
|---|---|---|
| `--space-4` | 4px | 細部の調整 |
| `--space-8` | 8px | 見出しとラベルの間、スマートフォンのナビゲーションの間隔 |
| `--space-12` | 12px | ボタンの上下、リスト項目の上下 |
| `--space-16` | 16px | 段落の間、スマートフォンの左右の余白 |
| `--space-24` | 24px | カードの内側、列の間隔、600px以上の左右の余白 |
| `--space-32` | 32px | 部品の間 |
| `--space-48` | 48px | まとまりの間 |
| `--space-64` | 64px | 作品グループの間、スマートフォンのセクション間 |
| `--space-96` | 96px | 600px以上のセクション間 |

線の太さ、影、文字に比例する値（`em`）、画像やヘッダーの寸法は余白ではないので、この表の対象外です。

## 文字

サイズは HIG の標準サイズ（Large）に合わせています。`display` だけは HIG に相当するものがないため、Material 3 の Display を使います。太さは 400 と 600 の2種類だけです。

| 変数 | サイズ | 用途 |
|---|---|---|
| `--type-display` | 45px、600px以上で57px | トップの名前 |
| `--type-large-title` | 34px | セクションの見出し、404の見出し |
| `--type-title-1` | 28px | グループの見出し、How I Volunteer |
| `--type-title-2` | 22px | カードの見出し、サイト名 |
| `--type-title-3` | 20px | リード文 |
| `--type-body` | 17px | 本文、リスト、ボタン、日本語のラベル |
| `--type-subhead` | 15px | ナビゲーション、注意書き、フッター |
| `--type-footnote` | 13px | 英語のラベル |

- 行間は HIG のアプリ向けの値（17/22）より広くします。長めの文章を読むページだからです。英語の本文は28px、日本語は32pxです。
- 1行の長さは `--measure`（36em）までにします。
- サイズは `rem` で指定し、ブラウザーの文字サイズ設定に追従させます。
- ラベルには `--type-label` を使います。英語は13px、日本語は本文と同じ17pxです。画数の多い漢字は小さいと読みにくいためです。本文とは太さと色で区別します。
- 字間を大きく広げるのはラベルだけです。英語は0.12em、日本語は0.08emにします。
- 日本語は本文、見出しとも Zen Old Mincho です。通常の太さに SemiBold、太字に Bold を割り当てます。細い明朝体は、暗い背景の小さな文字ではかすれて見えるためです。英字は本文が Source Serif 4、見出しが Playfair Display です。
- `fonts/` の Zen Old Mincho には、サイトで使う文字だけを入れています。日本語の文章に新しい文字を足したら、`python tools/subset_fonts.py <元のフォントのフォルダー>` で作り直します（`fonttools` と `brotli` が必要）。作り直さないと、その文字だけ別の書体で表示されます。

## レイアウト

| 画面幅 | 左右の余白 | 作品カード | 対応内容カード |
|---|---|---|---|
| 600px未満 | 16px | 1列 | 1列 |
| 600〜839px | 24px | 2列 | 1列 |
| 840px以上 | 24px | 2列 | 3列 |

- 最大幅は1120px、列の間隔はどの幅でも24pxです。
- 区切りは `em` で書き、文字を拡大した人にも狭い画面向けの配置が出るようにします。
- 横スクロールは幅320pxまで発生させません。

## 色

- 文字は `--text`（主）と `--muted`（補助）の2色です。ページとカードの背景に対して7:1以上、淡い金色（`--gold-soft`）が重なる部分でも4.5:1以上にします。
- 金色はリンク、操作部分、ラベルに使います。リンクは色だけに頼らず下線も付けます。
- 操作部分の枠線は `--line-control`（3:1以上）、飾りの線は `--line` を使います。

## 形と操作

- 角丸は `--radius-small`（8px）、`--radius`（16px）、`--radius-pill` の3種類です。金色の線を付けた辺は角を丸めません。
- 単独で置くリンクとボタンは44×44px以上にします。文章中のリンクは対象外です。
- 並べるボタンは大きさを揃え、優先度は塗りと枠線で区別します。
- キーボードの選択位置は2pxの金色の枠で示します。
- 「視差効果を減らす」「透明度を下げる」「コントラストを上げる」の設定に対応します。

## 変更するときの確認

- [ ] 余白、文字サイズ、角丸に変数以外の値を書いていない
- [ ] 英語版と日本語版の両方に反映した
- [ ] 幅320・375・600・840・1280pxで横スクロールが出ない
- [ ] 単独のリンクとボタンが44×44px以上ある

## 参照元

- Apple：[Layout](https://developer.apple.com/design/human-interface-guidelines/layout)、[Typography](https://developer.apple.com/design/human-interface-guidelines/typography)、[Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)、[Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)、[Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- Google：[文字のトークン](https://github.com/material-components/material-web/blob/main/tokens/versions/latest/sass/_md-sys-typescale.scss)、[Window size classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes)、[Grids and units](https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units)（m3.material.io は本文を取り出せなかったため、Google のほかの公式資料を使用）
- Microsoft：[Layout](https://fluent2.microsoft.design/layout)、[Typography](https://fluent2.microsoft.design/typography)、[Accessibility](https://fluent2.microsoft.design/accessibility)
- IBM：[Spacing](https://carbondesignsystem.com/elements/spacing/overview/)、[2x Grid](https://carbondesignsystem.com/elements/2x-grid/overview/)、[Type sets](https://carbondesignsystem.com/elements/typography/type-sets/)
- Atlassian：[Spacing](https://atlassian.design/foundations/spacing)、[Typography](https://atlassian.design/foundations/typography)
- Ant Design：[Layout](https://ant.design/docs/spec/layout)、[Font](https://ant.design/docs/spec/font)、[Grid](https://ant.design/components/grid)
