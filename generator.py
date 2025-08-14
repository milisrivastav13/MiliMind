import pyttsx3
from io import BytesIO
import random

# ---------------- Detailed AI/ML/DL topics ----------------
AI_TOPICS = {
    "AI": """Artificial Intelligence (AI) is a branch of computer science 
that aims to create machines capable of performing tasks that normally 
require human intelligence. This includes reasoning, learning, problem-solving, 
understanding language, and perception. AI can be categorized into 
narrow AI, which is specialized for specific tasks, and general AI, 
which can perform any intellectual task a human can do.""",

    "Machine Learning": """Machine Learning (ML) is a subset of AI that enables 
computers to learn from data without being explicitly programmed. 
It uses algorithms to identify patterns in data and make predictions or 
decisions based on new data. Common types include supervised learning, 
unsupervised learning, and reinforcement learning.""",

    "Deep Learning": """Deep Learning is a subset of ML that uses artificial neural networks 
with multiple layers to model complex patterns in data. It is widely used 
in image recognition, speech processing, and natural language understanding.""",

    "Supervised Learning": """Supervised learning is a type of machine learning where 
the model is trained on labeled data. The model learns to map inputs to outputs 
based on the examples provided. Common algorithms include linear regression, 
logistic regression, decision trees, and support vector machines.""",

    "Unsupervised Learning": """Unsupervised learning deals with unlabeled data. 
The model tries to find hidden patterns or structures in the input data. 
Common techniques include clustering (e.g., K-Means) and dimensionality reduction 
(e.g., PCA).""",

    "Reinforcement Learning": """Reinforcement Learning (RL) is a type of learning 
where an agent interacts with an environment and learns to take actions that 
maximize cumulative reward. Examples include Q-learning, Deep Q-Networks, and policy gradients.""",

    "Neural Network": """A Neural Network is a computational model inspired by 
the human brain, composed of interconnected nodes (neurons) arranged in layers. 
Neural networks are the foundation of deep learning and are used for tasks 
like classification, regression, and pattern recognition.""",

    "Convolutional Neural Network": """CNNs are a type of deep neural network 
designed for processing structured grid data like images. They use convolutional 
layers to automatically detect spatial hierarchies of features. Common in image 
recognition and computer vision tasks.""",

    "Recurrent Neural Network": """RNNs are designed for sequential data, 
like text or time series. They have connections that form cycles, enabling 
them to maintain a memory of previous inputs. LSTM and GRU are popular RNN variants.""",

    "Natural Language Processing": """NLP is a field of AI that focuses on 
the interaction between computers and human language. It includes tasks 
like text classification, sentiment analysis, translation, and question answering.""",

    "Feature Engineering": """Feature engineering is the process of selecting, 
modifying, or creating new features from raw data to improve the performance 
of machine learning models.""",

    "Dimensionality Reduction": """Dimensionality reduction techniques reduce 
the number of input variables while preserving as much information as possible. 
Examples include PCA, t-SNE, and LDA.""",

    "Gradient Descent": """Gradient descent is an optimization algorithm used 
to minimize the loss function in machine learning models by iteratively 
updating parameters in the direction of the steepest descent.""",

    "Overfitting": """Overfitting occurs when a model learns the training data 
too well, including noise, and performs poorly on unseen data. Regularization 
techniques can help prevent overfitting.""",

    "Underfitting": """Underfitting occurs when a model is too simple to capture 
the underlying patterns in the data, leading to poor performance on both 
training and test data.""",

    "Activation Function": """Activation functions introduce non-linearity into 
neural networks, allowing them to model complex patterns. Common examples 
include Sigmoid, ReLU, and Tanh.""",

    "Loss Function": """A loss function measures how well a model’s predictions 
match the actual labels. Common loss functions include Mean Squared Error (MSE) 
for regression and Cross-Entropy Loss for classification.""",

    "Optimization Algorithm": """Optimization algorithms adjust model parameters 
to minimize the loss function. Popular algorithms include Gradient Descent, 
Adam, RMSProp, and SGD.""",

    "Bias-Variance Tradeoff": """Bias-variance tradeoff is the balance between 
model complexity and generalization. High bias leads to underfitting, while 
high variance leads to overfitting.""",

    "Dropout": """Dropout is a regularization technique where randomly selected 
neurons are ignored during training, reducing overfitting and improving generalization.""",

    "Epoch": """An epoch is one complete pass through the entire training dataset 
during the training process of a machine learning model.""",

    "Batch Size": """Batch size is the number of training samples used in one 
iteration to update model parameters.""",

    "Learning Rate": """Learning rate is a hyperparameter that controls how 
much the model parameters are adjusted during training.""",

    "Data Preprocessing": """Data preprocessing involves cleaning, normalizing, 
and transforming raw data into a suitable format for training machine learning 
models. Steps may include scaling, encoding, and handling missing values.""",

    "Regularization": """Regularization techniques like L1, L2, and Dropout 
are used to prevent overfitting by penalizing complex models.""",

    "Computer Vision": """Computer vision is a field of AI that enables machines 
to interpret and understand visual data from the world. Tasks include image 
classification, object detection, and image segmentation.""",

    "Generative AI": """Generative AI refers to AI models that can generate 
new content such as text, images, or music. Examples include GPT models, 
VAEs, and GANs.""",

    "GAN": """Generative Adversarial Networks (GANs) consist of two neural networks: 
a generator and a discriminator. The generator creates data, and the discriminator 
tries to detect fake data, leading to realistic data generation over time.""",

    "Transfer Learning": """Transfer learning uses a pre-trained model on a new 
task, reducing training time and improving performance, especially with small datasets.""",

    "Hyperparameter Tuning": """Hyperparameter tuning involves finding the best 
set of parameters (like learning rate, batch size, number of layers) to optimize 
model performance.""",

    "Evaluation Metrics": """Evaluation metrics are used to assess the performance 
of a model. Common metrics include accuracy, precision, recall, F1-score, 
ROC-AUC, and mean squared error."""
}
EMOJIS = ["🤖", "🧠", "📊", "🔍", "🎯", "💡", "✨", "🖥️", "🌐", "📚"]

# ---------------- Text to Speech ----------------
def text_to_speech(text):
    audio_file = "ai_response.mp3"
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    engine.save_to_file(text, audio_file)
    engine.runAndWait()
    return audio_file

# ---------------- Meme link helper ----------------
import random
import urllib.parse

def get_meme_link(keyword):
    # List of fallback fun meme topics
    fun_memes = [
        "funny memes", "popular memes", "random memes",
        "cat memes", "dog memes", "relatable memes",
        "wholesome memes", "cute memes"
    ]
    
    # Use user keyword if it's meaningful, else random fallback
    if not keyword or keyword.strip().lower() in ["", "nothing", "meme", "popular meme"]:
        search_term = random.choice(fun_memes)
    else:
        search_term = f"{keyword} meme"

    # Encode search term for URL safety
    encoded_term = urllib.parse.quote_plus(search_term)
    return f"https://www.google.com/search?q={encoded_term}&tbm=isch"

# ---------------- Generate response ----------------
def generate_response(user_input, mode="text"):
    original_input =  user_input.strip()
    key = user_input.strip().lower()
    
    # Map shorthand
    mapping = {"ml": "Machine Learning", "dl": "Deep Learning", "ai": "AI", "rnn": "Recurrent Neural Network" , "cnn" : "Convolutional Neural Netwrok", "nlp" : "Natural Language Processing", "gen ai": "Generative AI"} 
    key = mapping.get(key, key.capitalize())

    # Fetch detailed explanation
    explanation = AI_TOPICS.get(key, 
        f"Sorry, I don't have a detailed explanation for '{user_input}'. {random.choice(EMOJIS)}")
    
    result = {"Text": explanation}

    if mode == "Audio":
        result["Audio"] = text_to_speech(explanation)
    elif mode == "Meme for Fun":
        result["Meme for Fun"] = get_meme_link(original_input)
    
    return result

# ---------------- Main for testing ----------------
if __name__ == "__main__":
    user_text = input("Enter your AI/ML/DL topic: ")
    mode = input("Select mode (Text/Audio/Meme for Fun): ").strip().lower()
    result = generate_response(user_text, mode)
    
    print(result["Text"])
    if mode == "Audio":
        print(f"Audio saved to: ai_response.mp3")
    if mode == "Meme for Fun":
        print(f"Meme link: {result['Meme']}")