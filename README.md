# Forest segmentation with U-Net

A university assignment that marks which pixels of an aerial image are forest. It compares a U-Net with a ResNet50 encoder trained from scratch with one that starts from ImageNet weights.

**More:** https://m-abdullah-ab.vercel.app/projects/forest-segmentation

![Saved output of the notebook](output.png)

## Saved test results

| Model | IoU | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|
| From scratch | 0.701 | 0.774 | 0.771 | 0.886 | 0.824 |
| ImageNet transfer | 0.599 | 0.599 | 0.599 | 1.000 | 0.749 |

A recall of 1.000 with precision equal to accuracy means the transfer model marked every pixel as forest. That run failed to learn, so it does not show that transfer learning is worse.

## Run it

Open `22L_6836_DL_Assignment_2.ipynb` in Google Colab with a GPU. `requirements.txt` lists the packages it imports.

- Dataset: Kaggle `quadeer15sh/augmented-forest-segmentation`. The notebook reads `meta_data.csv`, `images/` and `masks/` from `/content/Forest Segmented/`.
- Weights: ResNet50 ImageNet weights are downloaded by Keras. Training writes `segmentation_model.h5` and `segmentation_model_transfer.h5` to `/content/`.

## Limits

- The trained weights are not in the repo.
- The scratch model overfits: training accuracy 0.961, validation 0.774.
- The likely cause of the failed transfer run is missing ImageNet preprocessing: images are scaled to 0-1, but the pretrained ResNet50 expects `tf.keras.applications.resnet50.preprocess_input` on 0-255 values. This was not tested.
- The black "Transfer Model Prediction" panels in the saved image are not empty masks. Every pixel was predicted as forest, and the plot scaled that single value to black.
- The saved table and image come from the old code. It could truncate mask values just under 1 to 0 when computing the metrics, and it had the plot scaling above. Both are fixed but not re-run.
- GitHub Actions only checks that the code cells are valid Python (`pytest`). It does not run them.
