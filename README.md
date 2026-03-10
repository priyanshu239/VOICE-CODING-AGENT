# Voice Coding Agent 🎤💻

A Python project that converts **voice commands into C++ code skeletons** and automatically types them into the LeetCode editor.

## Features

* 🎤 Voice command recognition
* ⚡ Fast template-based code generation
* ⌨️ Automatic typing using PyAutoGUI
* 📚 Supports common DSA templates

## Example Commands

Say:

```
create vector
```

Output:

```cpp
vector<int> v;
```

Say:

```
write bfs
```

Output:

```cpp
queue<int> q;
vector<bool> vis(n, false);
```

Say:

```
binary search
```

Output:

```cpp
int binarySearch(vector<int> &arr, int x)
```

## Tech Stack

* Python
* SpeechRecognition
* PyAudio
* PyAutoGUI

## Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/voice-coding-agent.git
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the program:

```
python main.py
```

## How It Works

```
Voice → SpeechRecognition → Skeleton Generator → PyAutoGUI Typing → LeetCode Editor
```

## Future Improvements

* Add more DSA templates
* Improve command detection
* Continuous voice listening
