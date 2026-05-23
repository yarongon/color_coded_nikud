# Color Coded Nikud 🎨✍️

[![Python Version](https://img.shields.io/badge/python-%E2%89%A53.14-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Color Coded Nikud** is an interactive platform designed to help users process Hebrew text by applying and customizing *nikud* (vocalization). The application automates the generation of nikud, allows for manual fine-tuning, and color-codes the vocalization marks based on specific linguistic rules or grammatical meaning.

## ✨ Features

- **Text Input & Processing:** Seamlessly enter or paste plain Hebrew text.
- **Automatic Vocalization:** Automatically apply nikud to plain text using the highly accurate [Dicta Nakdan API](https://nakdan.dicta.org.il/).
- **Manual Correction & Override:** Manually review, edit, and fix the generated nikud, or paste pre-vocalized text directly into the platform.
- **Semantic Color Coding:** Render the finalized text with a dynamic color scheme where individual nikud marks are color-coded based on their grammatical meaning or user-defined rules.
- **Export & Copy:** Easily copy the beautifully rendered, color-coded text for external use.

## 🛠️ Technology Stack

- **Backend & Logic:** Python (utilizing `requests` for API integration)
- **Frontend / UI:** Streamlit *(Planned)*
- **External API:** Dicta Nakdan API
- **Rendering:** Custom HTML & CSS utilizing a layered text approach to individually isolate and color specific nikud marks.

## 📁 Project Structure

```text
color_coded_nikud/
├── pyproject.toml        # Project metadata and dependencies
├── uv.lock               # Dependency lock file (uv)
├── config.toml           # Application configuration (e.g., Nikud colors)
├── README.md             # Project documentation
├── research/             # Prototyping and research notebooks
├── src/                  # Application source code
└── tests/                # Unit tests (Planned)
```

## 🚀 Getting Started

### Prerequisites

- Python 3.14 or newer.
- We recommend using [`uv`](https://github.com/astral-sh/uv) for lightning-fast dependency and environment management.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/color_coded_nikud.git
   cd color_coded_nikud
   ```

2. **Install the required dependencies using `uv`:**
   ```bash
   uv sync
   ```

### Running the Application

Currently, the project is in the research and prototyping phase. Once the primary Streamlit interface is implemented, you will be able to run it using:

```bash
# Example execution (UI framework dependent)
uv run streamlit run src/main.py
```

*(Note: Check the `research/` directory for early prototypes and logic tests).*

## 📖 Usage Guide

The application supports two primary workflows:

1. **Automatic Workflow:**
   - Enter plain Hebrew text into the input field.
   - Click the **"Generate Nikud"** button to call the Dicta API.
   - Review and manually correct any generated nikud in the editor.
2. **Manual Workflow:**
   - Paste Hebrew text that already contains nikud directly into the editor.
3. **Color Coding & Export:**
   - The finalized text is automatically rendered with a beautiful, custom color scheme applied specifically to the nikud marks.
   - The final output is read-only but can be easily copied to your clipboard.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📄 License

This project is licensed under the [MIT License](LICENSE) - see the `LICENSE` file for details.

## 👤 Author

**Yaron Gonen**  
📧 [yaron.gonen@gmail.com](mailto:yaron.gonen@gmail.com)
