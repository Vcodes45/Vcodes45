# Profile README setup

This repository is the profile README for [@Vcodes45](https://github.com/Vcodes45). GitHub displays `README.md` on the profile when this public repository is named exactly `Vcodes45` and belongs to that account.

## Before publishing

1. Replace the clearly marked Portfolio, LeetCode, and Gmail placeholders in `README.md` with your own verified URLs or email address. Keep the navigation order as Portfolio, LinkedIn, LeetCode, Gmail.
2. Review the technical stack and project descriptions for accuracy. The featured project links are the live URLs supplied for this profile; no source repository link is implied.
3. Commit these files on the profile repository's default branch and push. This workspace has no local commit yet, while the public profile repository already exists. Reconcile its existing history before pushing; do not force push. The hero SVG and astronaut GIF live in `assets/` and need no external hosting.

## Turn on the contribution snake

1. In the repository's **Settings → Actions → General → Workflow permissions**, choose **Read and write permissions** and save. The workflow needs permission to publish the generated images to the `output` branch.
2. Open **Actions → Generate contribution snake → Run workflow**. The first successful run creates the `output` branch and its light and dark SVGs. The animation is scheduled to refresh every day at 03:23 UTC.
3. Refresh the profile after GitHub's image cache updates. Before the first workflow run, the snake image URLs will be empty.

The stats, language card, and streak are live third-party image services. They display public GitHub data rather than hard-coded numbers. If a service is temporarily unavailable, its image may be missing until it recovers.

## Artwork

`assets/interstellar-hero.svg` contains the black-hole illustration and SVG text animation. `assets/astronaut.gif` is a compact animated pixel sprite. The source for the GIF is `scripts/generate_astronaut.py`; run it with Python 3 and FFmpeg if you want to regenerate the GIF.
