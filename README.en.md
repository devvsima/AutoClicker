That's excellent\! You successfully demonstrated the exact steps needed to clone, set up the virtual environment correctly, and run the web version of the AutoClicker from the source code.

I will now update the **English README** to include a new **Ubuntu/Linux section** based on your successful terminal session, and I'll include the necessary prerequisite installation steps that solved your earlier issues.

Here is the updated section to be added to the English README under the **"🛠️ Development"** heading:

-----

## 🛠️ Development

... (Existing content here) ...

### Running on Ubuntu/Linux (Recommended Method)

If you prefer to run the program from source code on Linux, it is **highly recommended** to use a dedicated Python virtual environment (`venv`).

#### 1\. Install Prerequisites

First, ensure you have Git and the necessary Python tools installed system-wide:

```bash
# Install Git and the venv utility for your Python 3.12 version
sudo apt update
sudo apt install git python3.12-venv
```

#### 2\. Clone the Repository and Navigate

Clone the project and change into the project directory:

```bash
git clone git@github.com:kornev-zhora/python-helper-bot.git
cd python-helper-bot
```

#### 3\. Create and Activate the Virtual Environment

Create and activate the isolated environment. This step ensures you avoid the "externally-managed-environment" error and keeps system packages clean.

```bash
# Create the environment directory (.venv)
python3 -m venv .venv

# Activate the environment
source .venv/bin/activate
# Your terminal prompt should now start with (.venv)
```

#### 4\. Install Dependencies

Install all required packages into the active environment:

```bash
pip install -r requirements.txt
```

#### 5\. Run the Desired Interface

Once dependencies are installed, you can run any version using the `python` command:

**Web Interface (Console Visible):**

```bash
python web_autoclicker.py
```

*(The web interface will typically open automatically in your browser at `http://localhost:5000`)*

**Console Interface:**

```bash
python console_autoclicker.py
```

**GUI Interface:**

```bash
python autoclicker.py
```

*When you are finished, you can exit the virtual environment by typing `deactivate`.*


### Running on Ubuntu/Linux (Recommended Method)

If you prefer to run the program from source code on Linux, it is **highly recommended** to use a dedicated Python virtual environment (`venv`).

#### 1\. Install Prerequisites

First, ensure you have Git and the necessary Python tools installed system-wide:

```bash
# Install Git and the venv utility for your Python 3.12 version
sudo apt update
sudo apt install git python3.12-venv
```

#### 2\. Clone the Repository and Navigate

Clone the project and change into the project directory:


#### 3\. Create and Activate the Virtual Environment

Create and activate the isolated environment. This step ensures you avoid the "externally-managed-environment" error and keeps system packages clean.

```bash
# Create the environment directory (.venv)
python3 -m venv .venv

# Activate the environment
source .venv/bin/activate
# Your terminal prompt should now start with (.venv)
```

#### 4\. Install Dependencies

Install all required packages into the active environment:

```bash
pip install -r requirements.txt
```

#### 5\. Run the Desired Interface

Once dependencies are installed, you can run any version using the `python` command:

**Web Interface (Console Visible):**

```bash
python web_autoclicker.py
```

*(The web interface will typically open automatically in your browser at `http://localhost:5000`)*

**Console Interface:**

```bash
python console_autoclicker.py
```

**GUI Interface:**

```bash
python autoclicker.py
```

*When you are finished, you can exit the virtual environment by typing `deactivate`.*