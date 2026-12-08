"""مولّد تلقائياً — مكتبة sensa لـ APL.

مكتبة sensa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sensa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SENSA_FUNCS = {
    "سينسا_اسيتس_حمّل_يامل": "sensa.assets.load_yaml",
    "سينسا_بارامس_أساس_أساس_بارامس": "sensa.params.base.BaseParams",
    "سينسا_بارامس_أساس_أساس_بارامس_فاليدات_كوارجس": "sensa.params.base.BaseParams.validate_kwargs",
    "سينسا_بارامس_أساس_أساس_بارامس_فروم_يامل": "sensa.params.base.BaseParams.from_yaml",
    "سينسا_بارامس_بيانات_بيانات_بارامس": "sensa.params.data.DataParams",
    "سينسا_بارامس_بيانات_بيانات_بارامس_فاليدات_مسار": "sensa.params.data.DataParams.validate_path",
    "سينسا_بارامس_ترينير_ترينير_بارامس": "sensa.params.trainer.TrainerParams",
    "سينسا_بارامس_ترينير_ترينير_بارامس_فاليدات_وركيرس_بير_جبو": "sensa.params.trainer.TrainerParams.validate_workers_per_gpu",
    "سينسا_بارامس_لوس_لوس_بارامس": "sensa.params.loss.LossParams",
    "سينسا_بارامس_لوس_لوس_بارامس_فاليدات_مسار": "sensa.params.loss.LossParams.validate_path",
    "سينسا_بارامس_لير_اكتيفاتيون_بارامس": "sensa.params.layer.ActivationParams",
    "سينسا_بارامس_لير_اكتيفاتيون_بارامس_سيرياليز_اكت_لير": "sensa.params.layer.ActivationParams.serialize_act_layer",
    "سينسا_بارامس_لير_اكتيفاتيون_بارامس_فاليدات_اكت_لير": "sensa.params.layer.ActivationParams.validate_act_layer",
    "سينسا_بارامس_لير_نورم_2_د_بارامس": "sensa.params.layer.Norm2dParams",
    "سينسا_بارامس_لير_نورم_2_د_بارامس_سيرياليز_نورم_لير": "sensa.params.layer.Norm2dParams.serialize_norm_layer",
    "سينسا_بارامس_لير_نورم_2_د_بارامس_فاليدات_نورم_لير": "sensa.params.layer.Norm2dParams.validate_norm_layer",
    "سينسا_بارامس_لير_نورم_بارامس": "sensa.params.layer.NormParams",
    "سينسا_بارامس_لير_نورم_بارامس_سيرياليز_نورم_لير": "sensa.params.layer.NormParams.serialize_norm_layer",
    "سينسا_بارامس_لير_نورم_بارامس_فاليدات_نورم_لير": "sensa.params.layer.NormParams.validate_norm_layer",
    "سينسا_بارامس_موديل_موديل_بارامس": "sensa.params.model.ModelParams",
    "سينسا_بارامس_موديل_موديل_بارامس_فاليدات_مسار": "sensa.params.model.ModelParams.validate_path",
    "سينسا_بارامس_وبتيم_وبتيم_بارامس": "sensa.params.optim.OptimParams",
    "سينسا_بارامس_وبتيم_وبتيم_بارامس_فاليدات": "sensa.params.optim.OptimParams.validate",
    "سينسا_بارامس_وبتيم_وبتيم_بارامس_فاليدات_ديفاولتس": "sensa.params.optim.OptimParams.validate_defaults",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير": "sensa.data.base.BaseImageFolder",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_أضف_إلى_دباس": "sensa.data.base.BaseImageFolder.add_to_dbase",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_إلى_بيل": "sensa.data.base.BaseImageFolder.to_pil",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_إلى_تينسور": "sensa.data.base.BaseImageFolder.to_tensor",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_افتراضي_ترانسفورمس": "sensa.data.base.BaseImageFolder.default_transforms",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_افتراضي_ترانسفورمس_فاليداتيون": "sensa.data.base.BaseImageFolder.default_transforms_validation",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_افتراضي_سبيكس": "sensa.data.base.BaseImageFolder.default_specs",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_اقرأ_يماج": "sensa.data.base.BaseImageFolder.read_image",
    "سينسا_بيانات_أساس_أساس_يماج_فولدير_بروسيس": "sensa.data.base.BaseImageFolder.process",
    "سينسا_بيانات_اقرأ_يماجيس_اقرأ_لابيل_بير_فولدير": "sensa.data.read_images.read_label_per_folder",
    "سينسا_بيانات_اوجمينت_دوّر_90_س": "sensa.data.augment.Rotate90s",
    "سينسا_بيانات_اوجمينت_دوّر_90_س_فوروارد": "sensa.data.augment.Rotate90s.forward",
    "سينسا_بيانات_اوجمينت_عشوائي_هوريزونتال_فليب": "sensa.data.augment.RandomHorizontalFlip",
    "سينسا_بيانات_اوجمينت_عشوائي_هوريزونتال_فليب_فوروارد": "sensa.data.augment.RandomHorizontalFlip.forward",
    "سينسا_بيانات_دينو_داتاسيت": "sensa.data.dino.Dataset",
    "سينسا_بيانات_دينو_داتاسيت_افتراضي_ترانسفورمس": "sensa.data.dino.Dataset.default_transforms",
    "سينسا_بيانات_دينو_داتاسيت_افتراضي_ترانسفورمس_فاليداتيون": "sensa.data.dino.Dataset.default_transforms_validation",
    "سينسا_بيانات_دينو_داتاسيت_افتراضي_سبيكس": "sensa.data.dino.Dataset.default_specs",
    "سينسا_بيانات_ماي_داتاسيت": "sensa.data.mae.Dataset",
    "سينسا_بيانات_ماي_داتاسيت_افتراضي_ترانسفورمس": "sensa.data.mae.Dataset.default_transforms",
    "سينسا_بيانات_ماي_داتاسيت_افتراضي_ترانسفورمس_فاليداتيون": "sensa.data.mae.Dataset.default_transforms_validation",
    "سينسا_بيانات_يماجينيت_داتاسيت": "sensa.data.imagenet.Dataset",
    "سينسا_بيانات_يماجينيت_داتاسيت_افتراضي_ترانسفورمس": "sensa.data.imagenet.Dataset.default_transforms",
    "سينسا_بيانات_يماجينيت_داتاسيت_افتراضي_ترانسفورمس_فاليداتيون": "sensa.data.imagenet.Dataset.default_transforms_validation",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون": "sensa.trainer.base.BaseLightningVision",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_اوتو_سكال_لر": "sensa.trainer.base.BaseLightningVision.auto_scale_lr",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_جلب_بارام_جراوبس": "sensa.trainer.base.BaseLightningVision.get_param_groups",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_حدّث_لر": "sensa.trainer.base.BaseLightningVision.update_lr",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_ساف_اس_يماج": "sensa.trainer.base.BaseLightningVision.save_as_image",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_ضبط_يتيراتيونس": "sensa.trainer.base.BaseLightningVision.set_iterations",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_فريز_بارامس": "sensa.trainer.base.BaseLightningVision.freeze_params",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_كالكولات_لر": "sensa.trainer.base.BaseLightningVision.calculate_lr",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_كل_جاثير": "sensa.trainer.base.BaseLightningVision.all_gather",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_كونفيجور_وبتيميزيرس": "sensa.trainer.base.BaseLightningVision.configure_optimizers",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_ونفريز_بارامس": "sensa.trainer.base.BaseLightningVision.unfreeze_params",
    "سينسا_ترينير_أساس_أساس_ليغتنينج_فيسيون_يما_حدّث": "sensa.trainer.base.BaseLightningVision.ema_update",
    "سينسا_ترينير_بارام_جراوبينج_أساس_بارام_جراوبينج": "sensa.trainer.param_grouping.base_param_grouping",
    "سينسا_ترينير_بارام_جراوبينج_ميرج_بارام_جراوبس": "sensa.trainer.param_grouping.merge_param_groups",
    "سينسا_ترينير_ستشيدولير_فن_كوسين": "sensa.trainer.scheduler.fn_cosine",
    "سينسا_ترينير_ستشيدولير_فن_لينير": "sensa.trainer.scheduler.fn_linear",
    "سينسا_ترينير_سل_دينو_DINO": "sensa.trainer.ssl.dino.DINO",
    "سينسا_ترينير_سل_دينو_DINO_ترين_داتالودير": "sensa.trainer.ssl.dino.DINO.train_dataloader",
    "سينسا_ترينير_سل_دينو_DINO_ترينينج_ستيب": "sensa.trainer.ssl.dino.DINO.training_step",
    "سينسا_ترينير_سل_دينو_DINO_عند_بعد_باكوارد": "sensa.trainer.ssl.dino.DINO.on_after_backward",
    "سينسا_ترينير_سل_دينو_DINO_فوروارد": "sensa.trainer.ssl.dino.DINO.forward",
    "سينسا_ترينير_سل_ماي_MAE": "sensa.trainer.ssl.mae.MAE",
    "سينسا_ترينير_سل_ماي_MAE_ترين_داتالودير": "sensa.trainer.ssl.mae.MAE.train_dataloader",
    "سينسا_ترينير_سل_ماي_MAE_ترينينج_ستيب": "sensa.trainer.ssl.mae.MAE.training_step",
    "سينسا_ترينير_سل_ماي_MAE_فوروارد": "sensa.trainer.ssl.mae.MAE.forward",
    "سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير": "sensa.trainer.supervised.classifier.Classifier",
    "سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_فال_داتالودير": "sensa.trainer.supervised.classifier.Classifier.val_dataloader",
    "سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_فاليداتيون_ستيب": "sensa.trainer.supervised.classifier.Classifier.validation_step",
    "سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون": "sensa.trainer.supervised.classifier.ClassifierWithOutValidation",
    "سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون_ترين_داتالودير": "sensa.trainer.supervised.classifier.ClassifierWithOutValidation.train_dataloader",
    "سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون_ترينينج_ستيب": "sensa.trainer.supervised.classifier.ClassifierWithOutValidation.training_step",
    "سينسا_ترينير_سوبيرفيسيد_كلاسيفير_كلاسيفير_ويث_اوت_فاليداتيون_فوروارد": "sensa.trainer.supervised.classifier.ClassifierWithOutValidation.forward",
    "سينسا_لوس_أساس_أساس_لوس": "sensa.loss.base.BaseLoss",
    "سينسا_لوس_أساس_أساس_لوس_بويلد_فروم_يامل": "sensa.loss.base.BaseLoss.build_from_yaml",
    "سينسا_لوس_أساس_أساس_لوس_فريز_باراميتيرس": "sensa.loss.base.BaseLoss.freeze_parameters",
    "سينسا_لوس_أساس_أساس_لوس_فوروارد": "sensa.loss.base.BaseLoss.forward",
    "سينسا_لوس_أساس_أساس_لوس_ونفريز_باراميتيرس": "sensa.loss.base.BaseLoss.unfreeze_parameters",
    "سينسا_لوس_دينو_لوس_دينو_لوس": "sensa.loss.dino_loss.DinoLoss",
    "سينسا_لوس_دينو_لوس_دينو_لوس_حدّث_سينتير": "sensa.loss.dino_loss.DinoLoss.update_center",
    "سينسا_لوس_دينو_لوس_دينو_لوس_فوروارد": "sensa.loss.dino_loss.DinoLoss.forward",
    "سينسا_لوس_ريجيستري_بويلد_لوس": "sensa.loss.registry.build_loss",
    "سينسا_لوس_ريجيستري_ريجيستير_لوس": "sensa.loss.registry.register_loss",
    "سينسا_لوس_سفيريفاك_2_سفير_فاك_2": "sensa.loss.sphereface2.SphereFace2",
    "سينسا_لوس_سفيريفاك_2_سفير_فاك_2_فن_لوس": "sensa.loss.sphereface2.SphereFace2.fn_loss",
    "سينسا_لوس_سفيريفاك_2_سفير_فاك_2_فوروارد": "sensa.loss.sphereface2.SphereFace2.forward",
    "سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_لوس": "sensa.loss.cross_entropy.CrossEntropyLoss",
    "سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_لوس_فوروارد": "sensa.loss.cross_entropy.CrossEntropyLoss.forward",
    "سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_ويث_تارجيت_مينينج": "sensa.loss.cross_entropy.CrossEntropyWithTargetMining",
    "سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_ويث_تارجيت_مينينج_فن_لوس": "sensa.loss.cross_entropy.CrossEntropyWithTargetMining.fn_loss",
    "سينسا_لوس_كروس_ينتروبي_كروس_ينتروبي_ويث_تارجيت_مينينج_فوروارد": "sensa.loss.cross_entropy.CrossEntropyWithTargetMining.forward",
    "سينسا_لوس_كوسفاك_كوس_فاك": "sensa.loss.cosface.CosFace",
    "سينسا_لوس_كوسفاك_كوس_فاك_فن_لوس": "sensa.loss.cosface.CosFace.fn_loss",
    "سينسا_لوس_كوسفاك_كوس_فاك_فوروارد": "sensa.loss.cosface.CosFace.forward",
    "سينسا_لوس_مس_لوس_MSE_لوس": "sensa.loss.mse_loss.MSELoss",
    "سينسا_لوس_مس_لوس_MSE_لوس_فوروارد": "sensa.loss.mse_loss.MSELoss.forward",
    "سينسا_ليرس_آخر_بول_آخر_بول": "sensa.layers.last_pool.LastPool",
    "سينسا_ليرس_آخر_بول_آخر_بول_4_D": "sensa.layers.last_pool.LastPool4D",
    "سينسا_ليرس_آخر_بول_آخر_بول_4_D_فن_افج": "sensa.layers.last_pool.LastPool4D.fn_avg",
    "سينسا_ليرس_آخر_بول_آخر_بول_4_D_فن_فول": "sensa.layers.last_pool.LastPool4D.fn_full",
    "سينسا_ليرس_آخر_بول_آخر_بول_4_D_فن_هالف": "sensa.layers.last_pool.LastPool4D.fn_half",
    "سينسا_ليرس_آخر_بول_آخر_بول_4_D_فوروارد": "sensa.layers.last_pool.LastPool4D.forward",
    "سينسا_ليرس_آخر_بول_آخر_بول_فن_افج": "sensa.layers.last_pool.LastPool.fn_avg",
    "سينسا_ليرس_آخر_بول_آخر_بول_فن_توكين": "sensa.layers.last_pool.LastPool.fn_token",
    "سينسا_ليرس_آخر_بول_آخر_بول_فن_فول": "sensa.layers.last_pool.LastPool.fn_full",
    "سينسا_ليرس_آخر_بول_آخر_بول_فن_هالف": "sensa.layers.last_pool.LastPool.fn_half",
    "سينسا_ليرس_آخر_بول_آخر_بول_فوروارد": "sensa.layers.last_pool.LastPool.forward",
    "سينسا_ليرس_أساس_أساس_لير": "sensa.layers.base.BaseLayer",
    "سينسا_ليرس_أساس_أساس_لير_اسيرت_ونك": "sensa.layers.base.BaseLayer.assert_once",
    "سينسا_ليرس_أساس_أساس_لير_فوروارد": "sensa.layers.base.BaseLayer.forward",
    "سينسا_ليرس_أساس_أساس_لير_وارن_ونك": "sensa.layers.base.BaseLayer.warn_once",
    "سينسا_ليرس_اتينتيون_MLP": "sensa.layers.attention.MLP",
    "سينسا_ليرس_اتينتيون_أضف_روب_يمبيدينجس": "sensa.layers.attention.add_rope_embeddings",
    "سينسا_ليرس_اتينتيون_اتينتيون": "sensa.layers.attention.Attention",
    "سينسا_ليرس_اتينتيون_اتينتيون_فوروارد": "sensa.layers.attention.Attention.forward",
    "سينسا_ليرس_اتينتيون_كروس_اتينتيون": "sensa.layers.attention.CrossAttention",
    "سينسا_ليرس_اتينتيون_كروس_اتينتيون_فوروارد": "sensa.layers.attention.CrossAttention.forward",
    "سينسا_ليرس_اتينتيون_كروس_اتينتيون_لير": "sensa.layers.attention.CrossAttenttionLayer",
    "سينسا_ليرس_اتينتيون_كروس_اتينتيون_لير_فوروارد": "sensa.layers.attention.CrossAttenttionLayer.forward",
    "سينسا_ليرس_اتينتيون_ينكودير_لير": "sensa.layers.attention.EncoderLayer",
    "سينسا_ليرس_اتينتيون_ينكودير_لير_فوروارد": "sensa.layers.attention.EncoderLayer.forward",
    "سينسا_ليرس_بوسيتيونال_توكينس_سينكوس_1_د_بوسيتيونال_ينكودينج": "sensa.layers.positional_tokens.sincos_1d_positional_encoding",
    "سينسا_ليرس_بوسيتيونال_توكينس_سينكوس_2_د_بوسيتيونال_ينكودينج": "sensa.layers.positional_tokens.sincos_2d_positional_encoding",
    "سينسا_ليرس_ديت_دي_T": "sensa.layers.dyt.DyT",
    "سينسا_ليرس_ديت_دي_T_2_D": "sensa.layers.dyt.DyT2D",
    "سينسا_ليرس_ديت_دي_T_2_D_فوروارد": "sensa.layers.dyt.DyT2D.forward",
    "سينسا_ليرس_ديت_دي_T_2_D_يكسترا_ريبر": "sensa.layers.dyt.DyT2D.extra_repr",
    "سينسا_ليرس_ديت_دي_T_فوروارد": "sensa.layers.dyt.DyT.forward",
    "سينسا_ليرس_ديت_دي_T_يكسترا_ريبر": "sensa.layers.dyt.DyT.extra_repr",
    "سينسا_ليرس_رأس_ويث_تارجيت_مينينج_رأس_ويث_تارجيت_مينينج": "sensa.layers.head_with_target_mining.HeadWithTargetMining",
    "سينسا_ليرس_رأس_ويث_تارجيت_مينينج_رأس_ويث_تارجيت_مينينج_فوروارد": "sensa.layers.head_with_target_mining.HeadWithTargetMining.forward",
    "سينسا_ليرس_رأس_ويث_تارجيت_مينينج_رأس_ويث_تارجيت_مينينج_يكسترا_ريبر": "sensa.layers.head_with_target_mining.HeadWithTargetMining.extra_repr",
    "سينسا_ليرس_رأس_ويث_تارجيت_مينينج_مين_تارجيتس_حسب_ديستانك": "sensa.layers.head_with_target_mining.mine_targets_by_distance",
    "سينسا_ليرس_رمسنورم_RMS_نورم": "sensa.layers.rmsnorm.RMSNorm",
    "سينسا_ليرس_رمسنورم_RMS_نورم_2_D": "sensa.layers.rmsnorm.RMSNorm2D",
    "سينسا_ليرس_رمسنورم_RMS_نورم_2_D_فوروارد": "sensa.layers.rmsnorm.RMSNorm2D.forward",
    "سينسا_ليرس_رمسنورم_RMS_نورم_فوروارد": "sensa.layers.rmsnorm.RMSNorm.forward",
    "سينسا_ليرس_رمسنورم_RMS_نورم_يكسترا_ريبر": "sensa.layers.rmsnorm.RMSNorm.extra_repr",
    "سينسا_ليرس_ريجولاريزيد_ريسيدوال_ريجولاريزيد_ريسيدوال": "sensa.layers.regularized_residual.RegularizedResidual",
    "سينسا_ليرس_ريجولاريزيد_ريسيدوال_ريجولاريزيد_ريسيدوال_فوروارد": "sensa.layers.regularized_residual.RegularizedResidual.forward",
    "سينسا_ليرس_ريجولاريزيد_ريسيدوال_ريجولاريزيد_ريسيدوال_يكسترا_ريبر": "sensa.layers.regularized_residual.RegularizedResidual.extra_repr",
    "سينسا_ليرس_ريجولاريزير_ريجولاريز_DP": "sensa.layers.regularizer.RegularizeDP",
    "سينسا_ليرس_ريجولاريزير_ريجولاريز_DP_باكوارد": "sensa.layers.regularizer.RegularizeDP.backward",
    "سينسا_ليرس_ريجولاريزير_ريجولاريز_DP_فوروارد": "sensa.layers.regularizer.RegularizeDP.forward",
    "سينسا_ليرس_ريجولاريزير_ريجولاريز_JA": "sensa.layers.regularizer.RegularizeJA",
    "سينسا_ليرس_ريجولاريزير_ريجولاريز_JA_باكوارد": "sensa.layers.regularizer.RegularizeJA.backward",
    "سينسا_ليرس_ريجولاريزير_ريجولاريز_JA_فوروارد": "sensa.layers.regularizer.RegularizeJA.forward",
    "سينسا_ليرس_ماسك_وتيلس_عشوائي_ماسك_ينديسيس": "sensa.layers.mask_utils.random_mask_indices",
    "سينسا_ليرس_ماسك_وتيلس_ماسك_تينسور": "sensa.layers.mask_utils.mask_tensor",
    "سينسا_ليرس_ماسك_وتيلس_ونماسك_تينسور": "sensa.layers.mask_utils.unmask_tensor",
    "سينسا_ليرس_وتيلس_سينكوس_1_د_بوسيتيونال_ينكودينج": "sensa.layers.utils.sincos_1d_positional_encoding",
    "سينسا_ليرس_وتيلس_سينكوس_2_د_بوسيتيونال_ينكودينج": "sensa.layers.utils.sincos_2d_positional_encoding",
    "سينسا_ليرس_ينكودير_ينكودير": "sensa.layers.encoder.Encoder",
    "سينسا_ليرس_ينكودير_ينكودير_2": "sensa.layers.encoder.Encoder2",
    "سينسا_ليرس_ينكودير_ينكودير_2_ريسيز_بوس_توكين": "sensa.layers.encoder.Encoder2.resize_pos_token",
    "سينسا_ليرس_ينكودير_ينكودير_2_فروم_بارامس": "sensa.layers.encoder.Encoder2.from_params",
    "سينسا_ليرس_ينكودير_ينكودير_2_فوروارد": "sensa.layers.encoder.Encoder2.forward",
    "سينسا_ليرس_ينكودير_ينكودير_2_مدّد_سيزيس": "sensa.layers.encoder.Encoder2.extend_sizes",
    "سينسا_ليرس_ينكودير_ينكودير_ريسيز_بوس_توكين": "sensa.layers.encoder.Encoder.resize_pos_token",
    "سينسا_ليرس_ينكودير_ينكودير_فوروارد": "sensa.layers.encoder.Encoder.forward",
    "سينسا_ليرس_ينكودير_ينكودير_مدّد_سيزيس": "sensa.layers.encoder.Encoder.extend_sizes",
    "سينسا_ليرس_ينكودير_ينكودير_وس_سينكوس_بوس_توكين": "sensa.layers.encoder.Encoder.use_sincos_pos_token",
    "سينسا_موديلس_أساس_أساس_موديل": "sensa.models.base.BaseModel",
    "سينسا_موديلس_أساس_أساس_موديل_بويلد_فروم_يامل": "sensa.models.base.BaseModel.build_from_yaml",
    "سينسا_موديلس_أساس_أساس_موديل_حمّل_فروم_ماي": "sensa.models.base.BaseModel.load_from_mae",
    "سينسا_موديلس_أساس_أساس_موديل_فريز_باراميتيرس": "sensa.models.base.BaseModel.freeze_parameters",
    "سينسا_موديلس_أساس_أساس_موديل_فوروارد": "sensa.models.base.BaseModel.forward",
    "سينسا_موديلس_أساس_أساس_موديل_فوروارد_فيتوريس": "sensa.models.base.BaseModel.forward_features",
    "سينسا_موديلس_أساس_أساس_موديل_ونفريز_باراميتيرس": "sensa.models.base.BaseModel.unfreeze_parameters",
    "سينسا_موديلس_أساس_أساس_موديل_يكسبورت_إلى_ونكس": "sensa.models.base.BaseModel.export_to_onnx",
    "سينسا_موديلس_دينو_رأس_دينو_رأس": "sensa.models.dino_head.DinoHead",
    "سينسا_موديلس_دينو_رأس_دينو_رأس_فوروارد": "sensa.models.dino_head.DinoHead.forward",
    "سينسا_موديلس_دينو_رأس_دينو_رأس_فوروارد_فيتوريس": "sensa.models.dino_head.DinoHead.forward_features",
    "سينسا_موديلس_دينو_رأس_دينو_رأس_كانسيل_آخر_لير_جرادينتس": "sensa.models.dino_head.DinoHead.cancel_last_layer_gradients",
    "سينسا_موديلس_ريجيستري_بويلد_موديل": "sensa.models.registry.build_model",
    "سينسا_موديلس_ريجيستري_ريجيستير_موديل": "sensa.models.registry.register_model",
    "سينسا_موديلس_فيت_VIT": "sensa.models.vit.VIT",
    "سينسا_موديلس_فيت_VIT_فوروارد": "sensa.models.vit.VIT.forward",
    "سينسا_موديلس_فيت_VIT_فوروارد_فيتوريس": "sensa.models.vit.VIT.forward_features",
    "سينسا_موديلس_فيت_VIT_مدّد_سيزيس": "sensa.models.vit.VIT.extend_sizes",
    "سينسا_موديلس_فيت_بويلد_ستيم": "sensa.models.vit.build_stem",
    "سينسا_موديلس_فيت_ستيم_بارامس": "sensa.models.vit.StemParams",
    "سينسا_موديلس_فيت_ستيم_بارامس_فاليدات_اسم_طول": "sensa.models.vit.StemParams.validate_name_length",
    "سينسا_موديلس_كونفنيكست_بلوك": "sensa.models.convnext.Block",
    "سينسا_موديلس_كونفنيكست_بلوك_فروم_كوارجس": "sensa.models.convnext.Block.from_kwargs",
    "سينسا_موديلس_كونفنيكست_كونف_ني_كست": "sensa.models.convnext.ConvNeXt",
    "سينسا_موديلس_كونفنيكست_كونف_ني_كست_فروم_كوارجس": "sensa.models.convnext.ConvNeXt.from_kwargs",
    "سينسا_موديلس_كونفنيكست_كونف_ني_كست_فوروارد": "sensa.models.convnext.ConvNeXt.forward",
    "سينسا_موديلس_كونفنيكست_كونف_ني_كست_فوروارد_فيتوريس": "sensa.models.convnext.ConvNeXt.forward_features",
    "سينسا_موديلس_ماي_ديكودير_MAE_ديكودير": "sensa.models.mae_decoder.MAEDecoder",
    "سينسا_موديلس_ماي_ديكودير_MAE_ديكودير_فوروارد": "sensa.models.mae_decoder.MAEDecoder.forward",
    "سينسا_موديلس_ماي_ديكودير_MAE_ديكودير_فوروارد_فيتوريس": "sensa.models.mae_decoder.MAEDecoder.forward_features",
    "سينسا_وتيلس_حمّل_صفّي_حالة_قاموس": "sensa.utils.load.filter_state_dict",
    "سينسا_وتيلس_وبسكور_حالة_جلب_باسورد": "sensa.utils.obscure_state.get_password",
    "سينسا_وتيلس_وبسكور_حالة_شوفل_اند_ساف": "sensa.utils.obscure_state.shuffle_and_save",
    "سينسا_وتيلس_وبسكور_حالة_شوفل_تينسور": "sensa.utils.obscure_state.shuffle_tensor",
    "سينسا_وتيلس_وبسكور_حالة_ونشوفل_اند_حمّل": "sensa.utils.obscure_state.unshuffle_and_load",
    "سينسا_وتيلس_وبسكور_حالة_ونشوفل_تينسور": "sensa.utils.obscure_state.unshuffle_tensor",
}

SENSA_CONSTS = {
    "سينسا_اسيتس_تيسترون": "sensa.assets.TESTRUN",
    "سينسا_بيانات_اقرأ_يماجيس_تيسترون": "sensa.data.read_images.TESTRUN",
}

IMPORT_MODULES = ['sensa', 'sensa.assets', 'sensa.data.augment', 'sensa.data.base', 'sensa.data.dino', 'sensa.data.imagenet', 'sensa.data.mae', 'sensa.data.read_images', 'sensa.layers.attention', 'sensa.layers.base', 'sensa.layers.dyt', 'sensa.layers.encoder', 'sensa.layers.head_with_target_mining', 'sensa.layers.last_pool', 'sensa.layers.mask_utils', 'sensa.layers.positional_tokens', 'sensa.layers.regularized_residual', 'sensa.layers.regularizer', 'sensa.layers.rmsnorm', 'sensa.layers.utils', 'sensa.loss.base', 'sensa.loss.cosface', 'sensa.loss.cross_entropy', 'sensa.loss.dino_loss', 'sensa.loss.mse_loss', 'sensa.loss.registry', 'sensa.loss.sphereface2', 'sensa.models.base', 'sensa.models.convnext', 'sensa.models.dino_head', 'sensa.models.mae_decoder', 'sensa.models.registry', 'sensa.models.vit', 'sensa.params.base', 'sensa.params.data', 'sensa.params.layer', 'sensa.params.loss', 'sensa.params.model', 'sensa.params.optim', 'sensa.params.trainer', 'sensa.trainer.base', 'sensa.trainer.param_grouping', 'sensa.trainer.scheduler', 'sensa.trainer.ssl.dino', 'sensa.trainer.ssl.mae', 'sensa.trainer.supervised.classifier', 'sensa.utils.load', 'sensa.utils.obscure_state']
IMPORT_CHECK = r"(?<![\w.])(?:sensa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SENSA_HELP = [
    "# sensa - مكتبة sensa للغة APL",
]

_SENSA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sensa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SENSA_CONSTS:
        return SENSA_CONSTS[word]
    if word in SENSA_FUNCS:
        return SENSA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SENSA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SENSA_TOKEN.sub(_sensa_replace, text)
