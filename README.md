# Forest segmentation with U-Net

A university assignment that marks which pixels of an aerial image are forest. It compares a U-Net with a ResNet50 encoder trained from scratch with one that starts from ImageNet weights.

**More:** https://portfolio-zeta-flame-50.vercel.app/projects/forest-segmentation

![Saved output of the notebook](output.png)

## Saved test results

| Model | IoU | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|
| From scratch | 0.701 | 0.774 | 0.771 | 0.886 | 0.824 |
| ImageNet transfer | 0.599 | 0.599 | 0.599 | 1.000 | 0.749 |

A recall of 1.000 with precision equal to accuracy means the transfer model marked every pixel as forest. That run failed to learn, so it does not show that transfer learning is worse.

## Run it

Open `22L_6836_DL_Assignment_2.ipynb` in Google Colab with a GPU. It downloads the Kaggle dataset `quadeer15sh/augmented-forest-segmentation`.

## Limits

- The trained weights are not in the repo.
- The scratch model overfits: training accuracy 0.961, validation 0.774.
