# Phantom Assistant research

Experimental autoregressive language model trained from random initialization on original demonstration data; not a production chatbot.

CPU experiment: 285,600 trainable parameters; 86 training examples; 300 optimizer steps; sampled training loss 5.575571 → 0.554859. Sampled holdout loss 2.884897. Four local unit tests passed (UTF-8 roundtrip, causality, prompt masking, output shape and finite loss). However, outputs were incoherent and held-out arithmetic answers were incorrect. This is not suitable for shipping. No broad reasoning capability is claimed.

The complete launcher source has not yet been published. Phantom is an independent modified version of Modrinth App v0.24.0 (https://github.com/modrinth/code/tree/v0.24.0). Corresponding source and original notices are required before public executable distribution. No CurseForge or Mojang approval is claimed.
