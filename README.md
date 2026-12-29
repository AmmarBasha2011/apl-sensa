Last updated: 2026-12-08

# مكتبة sensa للغة APL

مكتبة sensa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sensa`.

## التثبيت

```
عمار مكتبة تحميل sensa
```

أو من داخل مشروعك:

```apl
استورد sensa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sensa`، فلازم تكون متسطبة:

```
pip install sensa
```

## الكلمات اللي بتضيفها

**207 عنصراً عربياً** (الدوال: 205، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينسا_اسيتس_حمّل_يامل` | `sensa.assets.load_yaml` | دالة |
| `سينسا_بارامس_أساس_أساس_بارامس` | `sensa.params.base.BaseParams` | دالة |
| `سينسا_بارامس_أساس_أساس_بارامس_فاليدات_كوارجس` | `sensa.params.base.BaseParams.validate_kwargs` | دالة |
| `سينسا_بارامس_أساس_أساس_بارامس_فروم_يامل` | `sensa.params.base.BaseParams.from_yaml` | دالة |
| `سينسا_بارامس_بيانات_بيانات_بارامس` | `sensa.params.data.DataParams` | دالة |
| `سينسا_بارامس_بيانات_بيانات_بارامس_فاليدات_مسار` | `sensa.params.data.DataParams.validate_path` | دالة |
| `سينسا_بارامس_ترينير_ترينير_بارامس` | `sensa.params.trainer.TrainerParams` | دالة |
| `سينسا_بارامس_ترينير_ترينير_بارامس_فاليدات_وركيرس_بير_جبو` | `sensa.params.trainer.TrainerParams.validate_workers_per_gpu` | دالة |
| `سينسا_بارامس_لوس_لوس_بارامس` | `sensa.params.loss.LossParams` | دالة |
| `سينسا_بارامس_لوس_لوس_بارامس_فاليدات_مسار` | `sensa.params.loss.LossParams.validate_path` | دالة |
| `سينسا_بارامس_لير_اكتيفاتيون_بارامس` | `sensa.params.layer.ActivationParams` | دالة |
| `سينسا_بارامس_لير_اكتيفاتيون_بارامس_سيرياليز_اكت_لير` | `sensa.params.layer.ActivationParams.serialize_act_layer` | دالة |
| `سينسا_بارامس_لير_اكتيفاتيون_بارامس_فاليدات_اكت_لير` | `sensa.params.layer.ActivationParams.validate_act_layer` | دالة |
| `سينسا_بارامس_لير_نورم_2_د_بارامس` | `sensa.params.layer.Norm2dParams` | دالة |
| `سينسا_بارامس_لير_نورم_2_د_بارامس_سيرياليز_نورم_لير` | `sensa.params.layer.Norm2dParams.serialize_norm_layer` | دالة |
| `سينسا_بارامس_لير_نورم_2_د_بارامس_فاليدات_نورم_لير` | `sensa.params.layer.Norm2dParams.validate_norm_layer` | دالة |
| `سينسا_بارامس_لير_نورم_بارامس` | `sensa.params.layer.NormParams` | دالة |
| `سينسا_بارامس_لير_نورم_بارامس_سيرياليز_نورم_لير` | `sensa.params.layer.NormParams.serialize_norm_layer` | دالة |
| `سينسا_بارامس_لير_نورم_بارامس_فاليدات_نورم_لير` | `sensa.params.layer.NormParams.validate_norm_layer` | دالة |
| `سينسا_بارامس_موديل_موديل_بارامس` | `sensa.params.model.ModelParams` | دالة |
| `سينسا_بارامس_موديل_موديل_بارامس_فاليدات_مسار` | `sensa.params.model.ModelParams.validate_path` | دالة |
| `سينسا_بارامس_وبتيم_وبتيم_بارامس` | `sensa.params.optim.OptimParams` | دالة |
| `سينسا_بارامس_وبتيم_وبتيم_بارامس_فاليدات` | `sensa.params.optim.OptimParams.validate` | دالة |
| `سينسا_بارامس_وبتيم_وبتيم_بارامس_فاليدات_ديفاولتس` | `sensa.params.optim.OptimParams.validate_defaults` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير` | `sensa.data.base.BaseImageFolder` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_أضف_إلى_دباس` | `sensa.data.base.BaseImageFolder.add_to_dbase` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_إلى_بيل` | `sensa.data.base.BaseImageFolder.to_pil` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_إلى_تينسور` | `sensa.data.base.BaseImageFolder.to_tensor` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_افتراضي_ترانسفورمس` | `sensa.data.base.BaseImageFolder.default_transforms` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_افتراضي_ترانسفورمس_فاليداتيون` | `sensa.data.base.BaseImageFolder.default_transforms_validation` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_افتراضي_سبيكس` | `sensa.data.base.BaseImageFolder.default_specs` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_اقرأ_يماج` | `sensa.data.base.BaseImageFolder.read_image` | دالة |
| `سينسا_بيانات_أساس_أساس_يماج_فولدير_بروسيس` | `sensa.data.base.BaseImageFolder.process` | دالة |
| `سينسا_بيانات_اقرأ_يماجيس_اقرأ_لابيل_بير_فولدير` | `sensa.data.read_images.read_label_per_folder` | دالة |
| `سينسا_بيانات_اوجمينت_دوّر_90_س` | `sensa.data.augment.Rotate90s` | دالة |
| `سينسا_بيانات_اوجمينت_دوّر_90_س_فوروارد` | `sensa.data.augment.Rotate90s.forward` | دالة |
| `سينسا_بيانات_اوجمينت_عشوائي_هوريزونتال_فليب` | `sensa.data.augment.RandomHorizontalFlip` | دالة |
| `سينسا_بيانات_اوجمينت_عشوائي_هوريزونتال_فليب_فوروارد` | `sensa.data.augment.RandomHorizontalFlip.forward` | دالة |
| `سينسا_بيانات_دينو_داتاسيت` | `sensa.data.dino.Dataset` | دالة |
| `سينسا_بيانات_دينو_داتاسيت_افتراضي_ترانسفورمس` | `sensa.data.dino.Dataset.default_transforms` | دالة |
| `سينسا_بيانات_دينو_داتاسيت_افتراضي_ترانسفورمس_فاليداتيون` | `sensa.data.dino.Dataset.default_transforms_validation` | دالة |
| `سينسا_بيانات_دينو_داتاسيت_افتراضي_سبيكس` | `sensa.data.dino.Dataset.default_specs` | دالة |
| `سينسا_بيانات_ماي_داتاسيت` | `sensa.data.mae.Dataset` | دالة |
| `سينسا_بيانات_ماي_داتاسيت_افتراضي_ترانسفورمس` | `sensa.data.mae.Dataset.default_transforms` | دالة |
| `سينسا_بيانات_ماي_داتاسيت_افتراضي_ترانسفورمس_فاليداتيون` | `sensa.data.mae.Dataset.default_transforms_validation` | دالة |
| `سينسا_بيانات_يماجينيت_داتاسيت` | `sensa.data.imagenet.Dataset` | دالة |
| `سينسا_بيانات_يماجينيت_داتاسيت_افتراضي_ترانسفورمس` | `sensa.data.imagenet.Dataset.default_transforms` | دالة |
| `سينسا_بيانات_يماجينيت_داتاسيت_افتراضي_ترانسفورمس_فاليداتيون` | `sensa.data.imagenet.Dataset.default_transforms_validation` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون` | `sensa.trainer.base.BaseLightningVision` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_اوتو_سكال_لر` | `sensa.trainer.base.BaseLightningVision.auto_scale_lr` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_جلب_بارام_جراوبس` | `sensa.trainer.base.BaseLightningVision.get_param_groups` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_حدّث_لر` | `sensa.trainer.base.BaseLightningVision.update_lr` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_ساف_اس_يماج` | `sensa.trainer.base.BaseLightningVision.save_as_image` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_ضبط_يتيراتيونس` | `sensa.trainer.base.BaseLightningVision.set_iterations` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_فريز_بارامس` | `sensa.trainer.base.BaseLightningVision.freeze_params` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_كالكولات_لر` | `sensa.trainer.base.BaseLightningVision.calculate_lr` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_كل_جاثير` | `sensa.trainer.base.BaseLightningVision.all_gather` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_كونفيجور_وبتيميزيرس` | `sensa.trainer.base.BaseLightningVision.configure_optimizers` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_ونفريز_بارامس` | `sensa.trainer.base.BaseLightningVision.unfreeze_params` | دالة |
| `سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_يما_حدّث` | `sensa.trainer.base.BaseLightningVision.ema_update` | دالة |
| `سينسا_ترينير_بارام_جراوبينج_أساس_بارام_جراوبينج` | `sensa.trainer.param_grouping.base_param_grouping` | دالة |
| `سينسا_ترينير_بارام_جراوبينج_ميرج_بارام_جراوبس` | `sensa.trainer.param_grouping.merge_param_groups` | دالة |
| `سينسا_ترينير_ستشيدولير_فن_كوسين` | `sensa.trainer.scheduler.fn_cosine` | دالة |
| `سينسا_ترينير_ستشيدولير_فن_لينير` | `sensa.trainer.scheduler.fn_linear` | دالة |
| `سينسا_ترينير_سل_دينو_DINO` | `sensa.trainer.ssl.dino.DINO` | دالة |
| `سينسا_ترينير_سل_دينو_DINO_ترين_داتالودير` | `sensa.trainer.ssl.dino.DINO.train_dataloader` | دالة |
| `سينسا_ترينير_سل_دينو_DINO_ترينينج_ستيب` | `sensa.trainer.ssl.dino.DINO.training_step` | دالة |
| `سينسا_ترينير_سل_دينو_DINO_عند_بعد_باكوارد` | `sensa.trainer.ssl.dino.DINO.on_after_backward` | دالة |
| `سينسا_ترينير_سل_دينو_DINO_فوروارد` | `sensa.trainer.ssl.dino.DINO.forward` | دالة |
| `سينسا_ترينير_سل_ماي_MAE` | `sensa.trainer.ssl.mae.MAE` | دالة |
| `سينسا_ترينير_سل_ماي_MAE_ترين_داتالودير` | `sensa.trainer.ssl.mae.MAE.train_dataloader` | دالة |
| `سينسا_ترينير_سل_ماي_MAE_ترينينج_ستيب` | `sensa.trainer.ssl.mae.MAE.training_step` | دالة |
| `سينسا_ترينير_سل_ماي_MAE_فوروارد` | `sensa.trainer.ssl.mae.MAE.forward` | دالة |
| `سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير` | `sensa.trainer.supervised.classifier.Classifier` | دالة |
| `سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_فال_داتالودير` | `sensa.trainer.supervised.classifier.Classifier.val_dataloader` | دالة |
| `سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_فاليداتيون_ستيب` | `sensa.trainer.supervised.classifier.Classifier.validation_step` | دالة |
| `سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون` | `sensa.trainer.supervised.classifier.ClassifierWithOutValidation` | دالة |
| `سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون_ترين_داتالودير` | `sensa.trainer.supervised.classifier.ClassifierWithOutValidation.train_dataloader` | دالة |
| `سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون_ترينينج_ستيب` | `sensa.trainer.supervised.classifier.ClassifierWithOutValidation.training_step` | دالة |
| `سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون_فوروارد` | `sensa.trainer.supervised.classifier.ClassifierWithOutValidation.forward` | دالة |
| `سينسا_لوس_أساس_أساس_لوس` | `sensa.loss.base.BaseLoss` | دالة |
| `سينسا_لوس_أساس_أساس_لوس_بويلد_فروم_يامل` | `sensa.loss.base.BaseLoss.build_from_yaml` | دالة |
| `سينسا_لوس_أساس_أساس_لوس_فريز_باراميتيرس` | `sensa.loss.base.BaseLoss.freeze_parameters` | دالة |
| `سينسا_لوس_أساس_أساس_لوس_فوروارد` | `sensa.loss.base.BaseLoss.forward` | دالة |
| `سينسا_لوس_أساس_أساس_لوس_ونفريز_باراميتيرس` | `sensa.loss.base.BaseLoss.unfreeze_parameters` | دالة |
| `سينسا_لوس_دينو_لوس_دينو_لوس` | `sensa.loss.dino_loss.DinoLoss` | دالة |
| `سينسا_لوس_دينو_لوس_دينو_لوس_حدّث_سينتير` | `sensa.loss.dino_loss.DinoLoss.update_center` | دالة |
| `سينسا_لوس_دينو_لوس_دينو_لوس_فوروارد` | `sensa.loss.dino_loss.DinoLoss.forward` | دالة |
| `سينسا_لوس_ريجيستري_بويلد_لوس` | `sensa.loss.registry.build_loss` | دالة |
| `سينسا_لوس_ريجيستري_ريجيستير_لوس` | `sensa.loss.registry.register_loss` | دالة |
| `سينسا_لوس_سفيريفاك_2_سفير_فاك_2` | `sensa.loss.sphereface2.SphereFace2` | دالة |
| `سينسا_لوس_سفيريفاك_2_سفير_فاك_2_فن_لوس` | `sensa.loss.sphereface2.SphereFace2.fn_loss` | دالة |
| `سينسا_لوس_سفيريفاك_2_سفير_فاك_2_فوروارد` | `sensa.loss.sphereface2.SphereFace2.forward` | دالة |
| `سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_لوس` | `sensa.loss.cross_entropy.CrossEntropyLoss` | دالة |
| `سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_لوس_فوروارد` | `sensa.loss.cross_entropy.CrossEntropyLoss.forward` | دالة |
| `سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_ويث_تارجيت_مينينج` | `sensa.loss.cross_entropy.CrossEntropyWithTargetMining` | دالة |
| `سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_ويث_تارجيت_مينينج_فن_لوس` | `sensa.loss.cross_entropy.CrossEntropyWithTargetMining.fn_loss` | دالة |
| `سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_ويث_تارجيت_مينينج_فوروارد` | `sensa.loss.cross_entropy.CrossEntropyWithTargetMining.forward` | دالة |
| `سينسا_لوس_كوسفاك_كوس_فاك` | `sensa.loss.cosface.CosFace` | دالة |
| `سينسا_لوس_كوسفاك_كوس_فاك_فن_لوس` | `sensa.loss.cosface.CosFace.fn_loss` | دالة |
| `سينسا_لوس_كوسفاك_كوس_فاك_فوروارد` | `sensa.loss.cosface.CosFace.forward` | دالة |
| `سينسا_لوس_مس_لوس_MSE_لوس` | `sensa.loss.mse_loss.MSELoss` | دالة |
| `سينسا_لوس_مس_لوس_MSE_لوس_فوروارد` | `sensa.loss.mse_loss.MSELoss.forward` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول` | `sensa.layers.last_pool.LastPool` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_4_D` | `sensa.layers.last_pool.LastPool4D` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_4_D_فن_افج` | `sensa.layers.last_pool.LastPool4D.fn_avg` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_4_D_فن_فول` | `sensa.layers.last_pool.LastPool4D.fn_full` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_4_D_فن_هالف` | `sensa.layers.last_pool.LastPool4D.fn_half` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_4_D_فوروارد` | `sensa.layers.last_pool.LastPool4D.forward` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_فن_افج` | `sensa.layers.last_pool.LastPool.fn_avg` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_فن_توكين` | `sensa.layers.last_pool.LastPool.fn_token` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_فن_فول` | `sensa.layers.last_pool.LastPool.fn_full` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_فن_هالف` | `sensa.layers.last_pool.LastPool.fn_half` | دالة |
| `سينسا_ليرس_آخر_بول_آخر_بول_فوروارد` | `sensa.layers.last_pool.LastPool.forward` | دالة |
| `سينسا_ليرس_أساس_أساس_لير` | `sensa.layers.base.BaseLayer` | دالة |
| `سينسا_ليرس_أساس_أساس_لير_اسيرت_ونك` | `sensa.layers.base.BaseLayer.assert_once` | دالة |
| `سينسا_ليرس_أساس_أساس_لير_فوروارد` | `sensa.layers.base.BaseLayer.forward` | دالة |
| `سينسا_ليرس_أساس_أساس_لير_وارن_ونك` | `sensa.layers.base.BaseLayer.warn_once` | دالة |
| `سينسا_ليرس_اتينتيون_MLP` | `sensa.layers.attention.MLP` | دالة |
| `سينسا_ليرس_اتينتيون_أضف_روب_يمبيدينجس` | `sensa.layers.attention.add_rope_embeddings` | دالة |
| `سينسا_ليرس_اتينتيون_اتينتيون` | `sensa.layers.attention.Attention` | دالة |
| `سينسا_ليرس_اتينتيون_اتينتيون_فوروارد` | `sensa.layers.attention.Attention.forward` | دالة |
| `سينسا_ليرس_اتينتيون_كروس_اتينتيون` | `sensa.layers.attention.CrossAttention` | دالة |
| `سينسا_ليرس_اتينتيون_كروس_اتينتيون_فوروارد` | `sensa.layers.attention.CrossAttention.forward` | دالة |
| `سينسا_ليرس_اتينتيون_كروس_اتينتيون_لير` | `sensa.layers.attention.CrossAttenttionLayer` | دالة |
| `سينسا_ليرس_اتينتيون_كروس_اتينتيون_لير_فوروارد` | `sensa.layers.attention.CrossAttenttionLayer.forward` | دالة |
| `سينسا_ليرس_اتينتيون_ينكودير_لير` | `sensa.layers.attention.EncoderLayer` | دالة |
| `سينسا_ليرس_اتينتيون_ينكودير_لير_فوروارد` | `sensa.layers.attention.EncoderLayer.forward` | دالة |
| `سينسا_ليرس_بوسيتيونال_توكينس_سينكوس_1_د_بوسيتيونال_ينكودينج` | `sensa.layers.positional_tokens.sincos_1d_positional_encoding` | دالة |
| `سينسا_ليرس_بوسيتيونال_توكينس_سينكوس_2_د_بوسيتيونال_ينكودينج` | `sensa.layers.positional_tokens.sincos_2d_positional_encoding` | دالة |
| `سينسا_ليرس_ديت_دي_T` | `sensa.layers.dyt.DyT` | دالة |
| `سينسا_ليرس_ديت_دي_T_2_D` | `sensa.layers.dyt.DyT2D` | دالة |
| `سينسا_ليرس_ديت_دي_T_2_D_فوروارد` | `sensa.layers.dyt.DyT2D.forward` | دالة |
| `سينسا_ليرس_ديت_دي_T_2_D_يكسترا_ريبر` | `sensa.layers.dyt.DyT2D.extra_repr` | دالة |
| `سينسا_ليرس_ديت_دي_T_فوروارد` | `sensa.layers.dyt.DyT.forward` | دالة |
| `سينسا_ليرس_ديت_دي_T_يكسترا_ريبر` | `sensa.layers.dyt.DyT.extra_repr` | دالة |
| `سينسا_ليرس_رأس_ويث_تارجيت_مينينج_رأس_ويث_تارجيت_مينينج` | `sensa.layers.head_with_target_mining.HeadWithTargetMining` | دالة |
| `سينسا_ليرس_رأس_ويث_تارجيت_مينينج_رأس_ويث_تارجيت_مينينج_فوروارد` | `sensa.layers.head_with_target_mining.HeadWithTargetMining.forward` | دالة |
| `سينسا_ليرس_رأس_ويث_تارجيت_مينينج_رأس_ويث_تارجيت_مينينج_يكسترا_ريبر` | `sensa.layers.head_with_target_mining.HeadWithTargetMining.extra_repr` | دالة |
| `سينسا_ليرس_رأس_ويث_تارجيت_مينينج_مين_تارجيتس_حسب_ديستانك` | `sensa.layers.head_with_target_mining.mine_targets_by_distance` | دالة |
| `سينسا_ليرس_رمسنورم_RMS_نورم` | `sensa.layers.rmsnorm.RMSNorm` | دالة |
| `سينسا_ليرس_رمسنورم_RMS_نورم_2_D` | `sensa.layers.rmsnorm.RMSNorm2D` | دالة |
| `سينسا_ليرس_رمسنورم_RMS_نورم_2_D_فوروارد` | `sensa.layers.rmsnorm.RMSNorm2D.forward` | دالة |
| `سينسا_ليرس_رمسنورم_RMS_نورم_فوروارد` | `sensa.layers.rmsnorm.RMSNorm.forward` | دالة |
| `سينسا_ليرس_رمسنورم_RMS_نورم_يكسترا_ريبر` | `sensa.layers.rmsnorm.RMSNorm.extra_repr` | دالة |
| `سينسا_ليرس_ريجولاريزيد_ريسيدوال_ريجولاريزيد_ريسيدوال` | `sensa.layers.regularized_residual.RegularizedResidual` | دالة |
| `سينسا_ليرس_ريجولاريزيد_ريسيدوال_ريجولاريزيد_ريسيدوال_فوروارد` | `sensa.layers.regularized_residual.RegularizedResidual.forward` | دالة |
| `سينسا_ليرس_ريجولاريزيد_ريسيدوال_ريجولاريزيد_ريسيدوال_يكسترا_ريبر` | `sensa.layers.regularized_residual.RegularizedResidual.extra_repr` | دالة |
| `سينسا_ليرس_ريجولاريزير_ريجولاريز_DP` | `sensa.layers.regularizer.RegularizeDP` | دالة |
| `سينسا_ليرس_ريجولاريزير_ريجولاريز_DP_باكوارد` | `sensa.layers.regularizer.RegularizeDP.backward` | دالة |
| `سينسا_ليرس_ريجولاريزير_ريجولاريز_DP_فوروارد` | `sensa.layers.regularizer.RegularizeDP.forward` | دالة |
| `سينسا_ليرس_ريجولاريزير_ريجولاريز_JA` | `sensa.layers.regularizer.RegularizeJA` | دالة |
| `سينسا_ليرس_ريجولاريزير_ريجولاريز_JA_باكوارد` | `sensa.layers.regularizer.RegularizeJA.backward` | دالة |
| `سينسا_ليرس_ريجولاريزير_ريجولاريز_JA_فوروارد` | `sensa.layers.regularizer.RegularizeJA.forward` | دالة |
| `سينسا_ليرس_ماسك_وتيلس_عشوائي_ماسك_ينديسيس` | `sensa.layers.mask_utils.random_mask_indices` | دالة |
| `سينسا_ليرس_ماسك_وتيلس_ماسك_تينسور` | `sensa.layers.mask_utils.mask_tensor` | دالة |
| `سينسا_ليرس_ماسك_وتيلس_ونماسك_تينسور` | `sensa.layers.mask_utils.unmask_tensor` | دالة |
| `سينسا_ليرس_وتيلس_سينكوس_1_د_بوسيتيونال_ينكودينج` | `sensa.layers.utils.sincos_1d_positional_encoding` | دالة |
| `سينسا_ليرس_وتيلس_سينكوس_2_د_بوسيتيونال_ينكودينج` | `sensa.layers.utils.sincos_2d_positional_encoding` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير` | `sensa.layers.encoder.Encoder` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_2` | `sensa.layers.encoder.Encoder2` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_2_ريسيز_بوس_توكين` | `sensa.layers.encoder.Encoder2.resize_pos_token` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_2_فروم_بارامس` | `sensa.layers.encoder.Encoder2.from_params` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_2_فوروارد` | `sensa.layers.encoder.Encoder2.forward` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_2_مدّد_سيزيس` | `sensa.layers.encoder.Encoder2.extend_sizes` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_ريسيز_بوس_توكين` | `sensa.layers.encoder.Encoder.resize_pos_token` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_فوروارد` | `sensa.layers.encoder.Encoder.forward` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_مدّد_سيزيس` | `sensa.layers.encoder.Encoder.extend_sizes` | دالة |
| `سينسا_ليرس_ينكودير_ينكودير_وس_سينكوس_بوس_توكين` | `sensa.layers.encoder.Encoder.use_sincos_pos_token` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل` | `sensa.models.base.BaseModel` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل_بويلد_فروم_يامل` | `sensa.models.base.BaseModel.build_from_yaml` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل_حمّل_فروم_ماي` | `sensa.models.base.BaseModel.load_from_mae` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل_فريز_باراميتيرس` | `sensa.models.base.BaseModel.freeze_parameters` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل_فوروارد` | `sensa.models.base.BaseModel.forward` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل_فوروارد_فيتوريس` | `sensa.models.base.BaseModel.forward_features` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل_ونفريز_باراميتيرس` | `sensa.models.base.BaseModel.unfreeze_parameters` | دالة |
| `سينسا_موديلس_أساس_أساس_موديل_يكسبورت_إلى_ونكس` | `sensa.models.base.BaseModel.export_to_onnx` | دالة |
| `سينسا_موديلس_دينو_رأس_دينو_رأس` | `sensa.models.dino_head.DinoHead` | دالة |
| `سينسا_موديلس_دينو_رأس_دينو_رأس_فوروارد` | `sensa.models.dino_head.DinoHead.forward` | دالة |
| `سينسا_موديلس_دينو_رأس_دينو_رأس_فوروارد_فيتوريس` | `sensa.models.dino_head.DinoHead.forward_features` | دالة |
| `سينسا_موديلس_دينو_رأس_دينو_رأس_كانسيل_آخر_لير_جرادينتس` | `sensa.models.dino_head.DinoHead.cancel_last_layer_gradients` | دالة |
| `سينسا_موديلس_ريجيستري_بويلد_موديل` | `sensa.models.registry.build_model` | دالة |
| `سينسا_موديلس_ريجيستري_ريجيستير_موديل` | `sensa.models.registry.register_model` | دالة |
| `سينسا_موديلس_فيت_VIT` | `sensa.models.vit.VIT` | دالة |
| `سينسا_موديلس_فيت_VIT_فوروارد` | `sensa.models.vit.VIT.forward` | دالة |
| `سينسا_موديلس_فيت_VIT_فوروارد_فيتوريس` | `sensa.models.vit.VIT.forward_features` | دالة |
| `سينسا_موديلس_فيت_VIT_مدّد_سيزيس` | `sensa.models.vit.VIT.extend_sizes` | دالة |
| `سينسا_موديلس_فيت_بويلد_ستيم` | `sensa.models.vit.build_stem` | دالة |
| `سينسا_موديلس_فيت_ستيم_بارامس` | `sensa.models.vit.StemParams` | دالة |
| `سينسا_موديلس_فيت_ستيم_بارامس_فاليدات_اسم_طول` | `sensa.models.vit.StemParams.validate_name_length` | دالة |
| `سينسا_موديلس_كونفنيكست_بلوك` | `sensa.models.convnext.Block` | دالة |
| `سينسا_موديلس_كونفنيكست_بلوك_فروم_كوارجس` | `sensa.models.convnext.Block.from_kwargs` | دالة |
| `سينسا_موديلس_كونفنيكست_كونف_ني_كست` | `sensa.models.convnext.ConvNeXt` | دالة |
| `سينسا_موديلس_كونفنيكست_كونف_ني_كست_فروم_كوارجس` | `sensa.models.convnext.ConvNeXt.from_kwargs` | دالة |
| `سينسا_موديلس_كونفنيكست_كونف_ني_كست_فوروارد` | `sensa.models.convnext.ConvNeXt.forward` | دالة |
| `سينسا_موديلس_كونفنيكست_كونف_ني_كست_فوروارد_فيتوريس` | `sensa.models.convnext.ConvNeXt.forward_features` | دالة |
| `سينسا_موديلس_ماي_ديكودير_MAE_ديكودير` | `sensa.models.mae_decoder.MAEDecoder` | دالة |
| `سينسا_موديلس_ماي_ديكودير_MAE_ديكودير_فوروارد` | `sensa.models.mae_decoder.MAEDecoder.forward` | دالة |
| `سينسا_موديلس_ماي_ديكودير_MAE_ديكودير_فوروارد_فيتوريس` | `sensa.models.mae_decoder.MAEDecoder.forward_features` | دالة |
| `سينسا_وتيلس_حمّل_صفّي_حالة_قاموس` | `sensa.utils.load.filter_state_dict` | دالة |
| `سينسا_وتيلس_وبسكور_حالة_جلب_باسورد` | `sensa.utils.obscure_state.get_password` | دالة |
| `سينسا_وتيلس_وبسكور_حالة_شوفل_اند_ساف` | `sensa.utils.obscure_state.shuffle_and_save` | دالة |
| `سينسا_وتيلس_وبسكور_حالة_شوفل_تينسور` | `sensa.utils.obscure_state.shuffle_tensor` | دالة |
| `سينسا_وتيلس_وبسكور_حالة_ونشوفل_اند_حمّل` | `sensa.utils.obscure_state.unshuffle_and_load` | دالة |
| `سينسا_وتيلس_وبسكور_حالة_ونشوفل_تينسور` | `sensa.utils.obscure_state.unshuffle_tensor` | دالة |
| `سينسا_اسيتس_تيسترون` | `sensa.assets.TESTRUN` | ثابت |
| `سينسا_بيانات_اقرأ_يماجيس_تيسترون` | `sensa.data.read_images.TESTRUN` | ثابت |
