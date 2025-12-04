# FL Controller (aerOS Federated Learning Orchestrator)

## Description

The **aerOS Federated Learning Orchestrator** is an application designed to coordinate and manage the federated learning process. This orchestrator is responsible for initiating, supervising, and controlling the training tasks of models distributed across different nodes.

## Project Structure

The `fl-orchestrator` directory contains the following files and folders:

- `constants.py`: Defines constants used in the application.
- `Dockerfile`: Configuration file to build the application's Docker image.
- `florchestator.py`: Main file containing the orchestrator's logic.
- `README.md`: This file, providing a detailed description of the project.
- `requirements.txt`: List of dependencies required to run the application.
- `utils.py`: Utility functions that assist in various tasks within the application.
- `static/`: Folder containing static files needed for the user interface.
- `templates/`: Folder containing HTML templates for the user interface.

## Installation

To install and run the orchestrator, follow these steps:

1. Clone the repository:
    ```sh
    git clone <REPOSITORY_URL>
    cd fl-orchestrator
    ```

2. Build the Docker image:
    ```sh
    docker build -t fl-orchestrator .
    ```

3. Run the Docker container:
    ```sh
    docker run -p 5000:5000 fl-orchestrator
    ```

## Usage

The orchestrator exposes several API routes to interact with the federated learning system. Some of the available routes are:

- `POST /orchestrator/startTrainingModel`: Starts the training of a model.
- `GET /orchestrator/callEnablers`: Calls the necessary components for training.
- `POST /orchestrator/trainedConfiguration`: Sends the trained configuration.
- `GET /orchestrator/persistConfiguration`: Retrieves the persistent configuration.
- `POST /orchestrator/showConfiguration`: Displays the current configuration.
- `GET /orchestrator/modelData`: Retrieves the list of available models.
- `GET /orchestrator/loadModelData`: Loads the model data.

## Development

To contribute to the development of the orchestrator, follow these steps:

1. Install the dependencies:
    ```sh
    pip install -r requirements.txt
    ```

2. Run the application locally:
    ```sh
    python florchestator.py
    ```

3. Make your changes and submit a pull request.
