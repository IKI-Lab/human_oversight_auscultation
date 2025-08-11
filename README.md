# When Human Oversight Fails in Medical AI

This project is designed to conduct experiments for the paper **When Human Oversight Fails in Medical AI**. It uses Pygame for the graphical user interface (GUI) to guide participants through the experiment.

## License

This project is licensed under a [CC BY 4.0 License](https://creativecommons.org/licenses/by/4.0/).  
You are free to use, share, and modify the content, as long as you **attribute the authors**.

## Project Structure
```bash
The project is organized as follows:\
├── main.py # Main entry point for the application\
├── util # Helper functions\
├──── ptext.py # pygame-text library for advanced formatting\
├── gui # main GUI classes\
├── instructions # Contains instructional screens for participants\
├── stimuli\
├──── video # Directory containing stimuli (audio, video, etc.)\
├──── csv\
├────── matrix.csv # Sequence matrix for trials\
├────── trials.csv # Main trial data\
├── requirements.txt # Python dependencies\
└── README.md\
```
## Setup

To set up and run the experiment, follow these steps:

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd auscultation_AI_noise_exp
   ```
2. **Install dependencies**: Ensure you have Python 3.13 installed. Then, install the required packages:
   ```bash
   pip install -r requirements.txt
   ```
3. **Install the module**
  ```bash
   pip install -e .
  ```
5. **Run `main.py` from `src` folder**

**Tools.py** - hier werden funktionen, die Screen-Templates erzeugen. Z.B. `screen_with_image(image: str)` nimmt ein Pfad zu einem Bild und gibt ein Screen mit dem Bild darauf.
