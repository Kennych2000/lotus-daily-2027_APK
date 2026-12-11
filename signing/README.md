# 簽章金鑰

`sideload.keystore` 是自行安裝（不上架）用的簽章金鑰，密碼 `lotusdaily`，故意放在公開 repo，
讓每次 GitHub Actions 產出的 APK 都用同一把金鑰，新版才能直接覆蓋安裝。

若日後要上架 Google Play，請改用私密金鑰：在 repo 的 Settings → Secrets and variables → Actions 新增
`KEYSTORE_BASE64`、`KEYSTORE_PASSWORD`、`KEY_ALIAS`、`KEY_PASSWORD`，工作流程會優先使用它們。
（換金鑰後，手機上的舊版需先移除再安裝新版。）
