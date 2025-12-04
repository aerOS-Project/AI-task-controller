# aerOS Federated Learning API

## Overview

The aerOS Federated Learning API provides data access functionalities for federated learning tasks. This API is built using Node.js and Babel, and it includes various scripts for building, starting, and managing the server.

## Quick Start

### Install Dependencies

To install the necessary dependencies, run:

```bash
$ npm install
```

### Start the Server

To start the server in development mode, run:

```bash
$ npm run start
```

To start the server in production mode, run:

```bash
$ npm run serve
```

### View the API

You can find the API at:
[http://localhost:3000](http://localhost:3000)

## Scripts

The following scripts are available in the `package.json` file:

- **build**: Cleans the `dist` directory and compiles the source code using Babel.
- **start**: Starts the server in development mode with `nodemon` and `babel-node`.
- **serve**: Cleans the `dist` directory, compiles the source code, and starts the server in production mode.
- **clean**: Removes the `dist` and `logs` directories.
- **lint**: Runs ESLint on the source code and fixes any issues.
- **format**: Formats the source code and JSON files using Prettier and ESLint.
- **docker-build**: Cleans the `dist` directory, compiles the source code, and builds a Docker image.
- **docker-up-dev**: Cleans the `dist` directory, compiles the source code, and starts the Docker containers in development mode.
- **init**: Restores the MongoDB database from the `seed` directory.


## API Endpoints

### Orchestrator Controller Endpoints

The orchestrator controller handles various endpoints related to orchestrating federated learning tasks.

- **GET /orchestrator/persistConfiguration**
  - **Summary**: Persist configuration
  - **Response**: 200 - Configuration persisted

- **POST /orchestrator/trainedConfiguration**
  - **Summary**: Trained configuration
  - **Response**: 200 - Configuration trained

- **GET /orchestrator/callEnablers**
  - **Summary**: Call components
  - **Response**: 200 - Enablers called

- **GET /orchestrator/loadModelData**
  - **Summary**: Load model data
  - **Response**: 200 - Model data loaded

- **GET /orchestrator/modelData**
  - **Summary**: Get model data
  - **Response**: 200 - Model data retrieved

- **POST /orchestrator/showConfiguration**
  - **Summary**: Show configuration
  - **Response**: 200 - Configuration shown

### Repository Controller Endpoints

The repository controller handles endpoints related to data repositories.

- **GET /repository/data**
  - **Summary**: Get repository data
  - **Response**: 200 - Repository data retrieved

- **POST /repository/data**
  - **Summary**: Add repository data
  - **Response**: 201 - Repository data added

- **PUT /repository/data**
  - **Summary**: Update repository data
  - **Response**: 200 - Repository data updated

- **DELETE /repository/data**
  - **Summary**: Delete repository data
  - **Response**: 200 - Repository data deleted

### Notification Controller Endpoints

The notification controller handles endpoints related to notifications.

- **GET /notification**
  - **Summary**: Get notifications
  - **Response**: 200 - Notifications retrieved

- **POST /notification**
  - **Summary**: Create notification
  - **Response**: 201 - Notification created

- **PUT /notification**
  - **Summary**: Update notification
  - **Response**: 200 - Notification updated

- **DELETE /notification**
  - **Summary**: Delete notification
  - **Response**: 200 - Notification deleted

### Swagger Documentation

The API documentation is generated using Swagger and can be accessed at `/api-docs`. The Swagger configuration is defined in `fl-api/swagger.js`.

## Configuration

The API uses a configuration file (`nodemon.json`) to manage the development server settings. The Babel configuration is defined in the `.babelrc` file, and ESLint settings are specified in the `.eslintrc` file. Prettier settings are defined in the `.prettierrc` file.


## Scripts

The following scripts are available in the `package.json` file:

- **build**: Cleans the `dist` directory and compiles the source code using Babel.
- **start**: Starts the server in development mode with `nodemon` and `babel-node`.
- **serve**: Cleans the `dist` directory, compiles the source code, and starts the server in production mode.
- **clean**: Removes the `dist` and `logs` directories.
- **lint**: Runs ESLint on the source code and fixes any issues.
- **format**: Formats the source code and JSON files using Prettier and ESLint.
- **docker-build**: Cleans the `dist` directory, compiles the source code, and builds a Docker image.
- **docker-up-dev**: Cleans the `dist` directory, compiles the source code, and starts the Docker containers in development mode.
- **init**: Restores the MongoDB database from the `seed` directory.

## Configuration

The API uses a configuration file (`nodemon.json`) to manage the development server settings. The Babel configuration is defined in the `.babelrc` file, and ESLint settings are specified in the `.eslintrc` file. Prettier settings are defined in the `.prettierrc` file.

## License

This project is licensed under the ISC License.

