import express from 'express';
import logger from '../config/winston';
import orchestratorService from '../services/orchestrator.service';

import CustomError from '../utils/CustomError';
import variables from '../utils/variables';

const router = express.Router();

// routes
/**
 * @swagger
 * /orchestrator/modelConfiguration:
 *   post:
 *     summary: Configure model
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               configuration:
 *                 type: object
 *                 example: { "param1": "value1", "param2": "value2" }
 *     responses:
 *       200:
 *         description: Model configuration successful
 */
router.post('/modelConfiguration', modelConfiguration);

/**
 * @swagger
 * /orchestrator/configurationByModel/{id}:
 *   get:
 *     summary: Get configuration by model ID
 *     parameters:
 *       - in: path
 *         name: id
 *         required: true
 *         schema:
 *           type: string
 *         description: Model ID
 *     responses:
 *       200:
 *         description: Model configuration retrieved
 */
router.get('/configurationByModel/:id', configurationModel);

/**
 * @swagger
 * /orchestrator/updateConfiguration:
 *   post:
 *     summary: Update model configuration
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               configuration:
 *                 type: object
 *                 example: { "param1": "newValue1", "param2": "newValue2" }
 *     responses:
 *       200:
 *         description: Model configuration updated
 */
router.post('/updateConfiguration', updateConfiguration);

/**
 * @swagger
 * /orchestrator/startTrainingModel:
 *   post:
 *     summary: Start model training
 *     responses:
 *       200:
 *         description: Model training started
 */
router.post('/startTrainingModel', startTrainingModel);

/**
 * @swagger
 * /orchestrator/callEnablers:
 *   get:
 *     summary: Call components
 *     responses:
 *       200:
 *         description: Enablers called
 */
router.get('/callEnablers', callEnablers);

/**
 * @swagger
 * /orchestrator/loadModelData:
 *   get:
 *     summary: Load model data
 *     responses:
 *       200:
 *         description: Model data loaded
 */
router.get('/loadModelData',loadModelData);

/**
 * @swagger
 * /orchestrator/modelData:
 *   get:
 *     summary: Get model data
 *     responses:
 *       200:
 *         description: Model data retrieved
 */
router.get('/modelData',modelData);

/**
 * @swagger
 * /orchestrator/showConfiguration:
 *   post:
 *     summary: Show configuration
 *     responses:
 *       200:
 *         description: Configuration shown
 */
router.post('/showConfiguration',showConfiguration);

/**
 * @swagger
 * /orchestrator/persistConfiguration:
 *   get:
 *     summary: Persist configuration
 *     responses:
 *       200:
 *         description: Configuration persisted
 */
router.get('/persistConfiguration',persistConfiguration);

/**
 * @swagger
 * /orchestrator/trainedConfiguration:
 *   post:
 *     summary: Trained configuration
 *     responses:
 *       200:
 *         description: Configuration trained
 */
router.post('/trainedConfiguration',trainedConfiguration);
export default router;

// Implementation
async function modelConfiguration(req, res) {
	const configuration = req.body;
	try {
		const data = await orchestratorService.modelConfiguration(configuration);
	res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			error: {
				status: 'Error',
				message: 'An error occurred'
			}
		});
	}
	return null;
}
async function trainedConfiguration(req, res) {
	const configurationId = req.body;
	try {
		const data = await orchestratorService.trainedConfiguration(configurationId);
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			error: {
				status: 'Error',
				message: 'An error occurred'
			}
		});
	}
	return null;
}
async function persistConfiguration(req, res) {
	try {
		const data = await orchestratorService.persistConfig();
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			error: {
				status: 'Error',
				message: 'An error occurred'
			}
		});
	}
	return null;
}
async function showConfiguration(req, res) {
	const configuration = req.body;
	try {
		const data = await orchestratorService.showConfiguration(configuration);
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			error: {
				status: 'Error',
				message: 'An error occurred'
			}
		});
	}
	return null;
}
async function configurationModel(req, res) {
	const { params: { id } = { id: null } } = req;
	try {
		const data = await orchestratorService.configurationModel(id);

		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			status: 'Error',
			message: 'An error occurred'
		});
	}
	return null;
}

async function updateConfiguration(req, res) {
	const configuration = req.body;
	try {
		const data = await orchestratorService.updateConfiguration(configuration);
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			error: {
				status: 'Error',
				message: 'An error occurred'
			}
		});
	}
	return null;
}

async function startTrainingModel(req, res) {
	const model = req.body;
	try {
		const data = await orchestratorService.startTrainingModel(model);
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			error: {
				status: 'Error',
				message: 'An error occurred'
			}
		});
	}
	return null;
}

async function callEnablers(req, res) {
	const { params: { id } = { id: null } } = req;

	try {
		const data = await orchestratorService.callEnablers();
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			status: 'Error',
			message: 'An error occurred'
		});
	}
	return null;
}

async function loadModelData(req, res) {
	try {
		const data = await orchestratorService.loadModelData();
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			status: 'Error',
			message: 'An error occurred'
		});
	}
	return null;
}

async function modelData(req, res) {
	try {
		const data = await orchestratorService.modelData();
		res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: data
		});
	} catch (error) {
		logger.error(error);
		if (error instanceof CustomError) {
			// eslint-disable-next-line
			const { message, name, stack, type } = error;
			return res.status(type).json({
				status: name,
				message: message.message
			});
		}
		return res.status(variables.NOT_FOUND).json({
			status: 'Error',
			message: 'An error occurred'
		});
	}
	return null;
}
