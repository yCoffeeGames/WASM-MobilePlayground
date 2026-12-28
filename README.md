# VECTOR ZERO

A four-minute drone survival game built in Unreal Engine 5.9 for WebGPU. Use current Chrome or Edge on a WebGPU-capable
machine.

## 发布到 GitHub Pages

新建空仓库，确认 Git LFS 可用，在 Settings → Pages 中选择 GitHub Actions。
将下面命令中的 OWNER 和 REPOSITORY 替换为仓库所有者和名称。在当前目录执行后，工作流会校验大文件、
解包并发布站点。后续只需推送 main。不要直接发布分支，也不要使用 GitHub 网页上传 ZIP。
首次联网启动请等到主菜单出现，再测试离线重开。离线缓存依赖浏览器的存储策略。

## Publish

Create an empty GitHub repository with Git LFS, Actions and Pages available. In Settings → Pages select **GitHub
Actions** as the source. With Git LFS installed and the remote configured, push the main branch.

```sh
git remote add origin https://github.com/OWNER/REPOSITORY.git
git push -u origin main
```

The workflow downloads the archive through Git LFS, checks its SHA-256 digest and publishes only the unpacked site. Do
not publish the branch directly. LFS storage and downloads count toward the account quota. No Unreal Engine installation
or personal access token is needed on the runner.

## Preview

In a fresh clone with Python 3.11 or newer, run `git lfs pull`, then `python prepare.py`. The output is in `site/`.
Serve it at localhost or HTTPS with JavaScript MIME types and support for byte-range requests. Opening index.html as a
file will not work. The UE service worker establishes cross-origin isolation after the first navigation. Use the site
directly in a top-level tab.

## Play

Press Enter or tap to launch. Use WASD to fly, mouse or arrows to aim, left mouse to fire, Space to dash, P or Esc to
pause. Touch controls use two sticks and separate fire and dash buttons. Install through Chrome's menu or Safari's Share
sheet. Allow the first load to complete before going offline. Use `?compat=1` for the adapter report or `?debug=1` for
diagnostics.

The repository contains the packaged game and deployment tooling only. Unreal Engine is a trademark or registered
trademark of Epic Games, Inc. in the United States of America and elsewhere. Unreal Engine, Copyright 1998–2026, Epic
Games, Inc. All rights reserved.
