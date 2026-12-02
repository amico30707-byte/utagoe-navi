# utagoe-navi.jp のDNSのメモ（2026-12-02 時点）

サイトはGitHub Pagesで動いています。ネームサーバーは XServer Domain（ns1〜3.xdomain.ne.jp）。
エックスサーバーのサーバーパネルにドメインを足すと、ここのAレコードが
サーバーのIPに書きかわり、サイトが見えなくなることがあります。
そうなったら、下の内容にもどしてください。

| 種類 | 名前 | 内容 |
|---|---|---|
| A | @（utagoe-navi.jp） | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | amico30707-byte.github.io. |
| TXT | @ | google-site-verification=n5JWdXk0aB-YDcPQnafJm2ejvtNFEP5agEe1tvRVuVQ |

MXレコードは、いまはありません（メールは使っていない状態）。
メールを使うときは、MXを「エックスサーバーのメールのホスト名」にします。
ドメインそのもの（utagoe-navi.jp）をMXにすると、Aレコードの先（GitHub）へ
メールが行ってしまい、届きません。
