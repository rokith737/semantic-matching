##### \# AI-Driven Semantic Matching System

##### 

##### \## Project Overview

##### 

##### An AI-driven semantic matching system that compares

##### text based on its meaning rather than exact keyword

##### matches. The application uses Sentence Transformers

##### and cosine similarity to identify relevant text and

##### rank results based on semantic similarity.

##### 

##### The system combines a FastAPI backend with a React.js

##### frontend to provide an interactive text-matching

##### experience.

##### 

##### \## Key Features

##### 

##### \- AI-powered semantic text matching

##### \- Context-based text comparison

##### \- Sentence embedding generation

##### \- Cosine similarity scoring

##### \- Relevance-based result ranking

##### \- Interactive React.js interface

##### \- REST API integration

##### \- Docker-based containerization

##### \- Model performance evaluation

##### 

##### \## Technology Stack

##### 

##### | Component | Technology |

##### |-----------|------------|

##### | Programming | Python, JavaScript |

##### | Frontend | React.js, Vite |

##### | Backend | FastAPI, Uvicorn |

##### | AI Model | Sentence Transformers |

##### | Pretrained Model | all-MiniLM-L6-v2 |

##### | Similarity Metric | Cosine Similarity |

##### | Containerization | Docker, Docker Compose |

##### | Version Control | Git, GitHub |

##### 

##### \## System Architecture

##### 

##### ```text

##### User Input

##### &#x20;   |

##### &#x20;   v

##### React.js Frontend

##### &#x20;   |

##### &#x20;   v

##### FastAPI Backend

##### &#x20;   |

##### &#x20;   v

##### Sentence Transformer Model

##### &#x20;   |

##### &#x20;   v

##### Sentence Embedding Generation

##### &#x20;   |

##### &#x20;   v

##### Cosine Similarity Calculation

##### &#x20;   |

##### &#x20;   v

##### Ranked Matching Results

##### ```

##### 

##### \## How It Works

##### 

##### 1\. The user enters a query and comparison criteria.

##### 2\. The frontend sends the input to the FastAPI backend.

##### 3\. Sentence Transformers convert the text into

##### &#x20;  numerical vector embeddings.

##### 4\. Cosine similarity measures the semantic relevance

##### &#x20;  between the query and each criterion.

##### 5\. Results are ranked according to similarity scores.

##### 6\. The frontend displays the matching results.

##### 

##### \## Project Structure

##### 

##### ```text

##### semantic-matching/

##### ├── backend/

##### │   ├── main.py

##### │   ├── eval.py

##### │   ├── eval\_pairs.csv

##### │   ├── requirements.txt

##### │   └── Dockerfile

##### ├── frontend/

##### │   ├── src/

##### │   ├── index.html

##### │   ├── package.json

##### │   ├── vite.config.js

##### │   └── Dockerfile

##### ├── docker-compose.yml

##### ├── .gitignore

##### └── README.md

##### ```

##### 

##### \## Installation and Execution

##### 

##### \### Clone the Repository

##### 

##### ```bash

##### git clone https://github.com/rokith737/semantic-matching.git

##### cd semantic-matching

##### ```

##### 

##### \### Method 1: Using Docker

##### 

##### ```bash

##### docker compose up --build

##### ```

##### 

##### \### Method 2: Manual Installation

##### 

##### Backend:

##### 

##### ```bash

##### cd backend

##### pip install -r requirements.txt

##### uvicorn main:app --reload

##### ```

##### 

##### Frontend (in a separate terminal):

##### 

##### ```bash

##### cd frontend

##### npm install

##### npm run dev

##### ```

##### 

##### \## Application URLs

##### 

##### \- Frontend: http://localhost:5173

##### \- Backend: http://localhost:8000

##### \- API Documentation: http://localhost:8000/docs

##### 

##### \## API Endpoints

##### 

##### | Method | Endpoint | Description |

##### |--------|----------|-------------|

##### | GET | /health | Check backend availability |

##### | POST | /match | Perform semantic text matching |

##### 

##### \## Semantic Similarity

##### 

##### The system uses the all-MiniLM-L6-v2 Sentence

##### Transformer model to generate sentence embeddings.

##### 

##### Cosine similarity measures the relationship between

##### these embeddings. Higher similarity scores indicate

##### stronger semantic relevance between the input texts.

##### 

##### Unlike traditional keyword matching, semantic matching

##### can identify related sentences even when they use

##### different words.

##### 

##### \## Model Evaluation

##### 

##### The project includes an evaluation script to assess

##### matching performance using labelled sentence pairs.

##### 

##### ```bash

##### cd backend

##### python eval.py 0.40

##### ```

##### 

##### The similarity threshold is optional and can be

##### adjusted according to application requirements.

##### 

##### The bundled dataset contains eight sample pairs.

##### Replace eval\_pairs.csv with a larger labelled dataset

##### for comprehensive performance evaluation.

##### 

##### \## Potential Applications

##### 

##### \- Resume and job description matching

##### \- Intelligent document retrieval

##### \- Semantic search engines

##### \- Recommendation systems

##### \- Text similarity analysis

##### \- Question and answer matching

##### 

##### \## Future Enhancements

##### 

##### \- Database integration

##### \- Multilingual text matching

##### \- Vector database integration

##### \- Large-scale document matching

##### \- Advanced model evaluation

##### \- Cloud deployment

##### 

##### \## Author

##### 

##### Rokith S

##### 

##### B.Tech Computer Science and Engineering

##### (Artificial Intelligence and Machine Learning)

##### 

##### GitHub: https://github.com/rokith737

