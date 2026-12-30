# Food delivery chatbot fine-tuning

The notebook converts CSV conversations to a Hugging Face dataset, formats user and bot turns for causal language modeling, fine-tunes DistilGPT-2, and generates sample replies. Trainer checkpoints and the exported model are written locally.

Open `food_delivery_chatbot.ipynb` in Colab or Jupyter with pandas, PyTorch, Transformers, Datasets and Accelerate available. Start the kernel in this application directory so the notebook can read the bundled [food_delivery_chat.csv](food_delivery_chat.csv) by its existing relative path. The CSV contains 77 conversation pairs with `user_input` and `bot_response` columns. For a hosted notebook, place the CSV in the kernel's working directory. The runtime needs the DistilGPT-2 model weights and enough compute for training. A GPU can help.
