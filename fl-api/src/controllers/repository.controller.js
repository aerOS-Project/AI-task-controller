import express from 'express';
import logger from '../config/winston';
import repositoryService from '../services/repository.service';

import CustomError from '../utils/CustomError';
import variables from '../utils/variables';

const router = express.Router();

// routes
/**
 * @swagger
 * /repository/getModels:
 *   get:
 *     summary: Get all models
 *     responses:
 *       200:
 *         description: Models retrieved successfully
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: "OK"
 *                 message:
 *                   type: array
 *                   items:
 *                     type: object
 *                     properties:
 *                       id:
 *                         type: string
 *                       name:
 *                         type: string
 *                       version:
 *                         type: string
 */
router.get('/getModels', getModels);

/**
 * @swagger
 * /repository/availableModels:
 *   get:
 *     summary: Get available models
 *     responses:
 *       200:
 *         description: Available models retrieved successfully
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: "OK"
 *                 message:
 *                   type: array
 *                   items:
 *                     type: object
 *                     properties:
 *                       id:
 *                         type: string
 *                       name:
 *                         type: string
 *                       version:
 *                         type: string
 */
router.get('/availableModels/', availableModels);

/**
 * @swagger
 * /repository/downloadModel:
 *   post:
 *     summary: Download a model
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               modelId:
 *                 type: string
 *                 example: "12345"
 *     responses:
 *       200:
 *         description: Model downloaded successfully
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: "OK"
 *                 message:
 *                   type: string
 *                   example: "Model downloaded"
 */
router.post('/downloadModel', downloadModel);

/**
 * @swagger
 * /repository/shell/model/{id}/{version}/{configid}:
 *   get:
 *     summary: Get shell model by ID, version, and config ID
 *     parameters:
 *       - in: path
 *         name: id
 *         required: true
 *         schema:
 *           type: string
 *         description: The model ID
 *       - in: path
 *         name: version
 *         required: true
 *         schema:
 *           type: string
 *         description: The model version
 *       - in: path
 *         name: configid
 *         required: true
 *         schema:
 *           type: string
 *         description: The configuration ID
 *     responses:
 *       200:
 *         description: Shell model retrieved successfully
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: "OK"
 *                 message:
 *                   type: object
 *                   example: { "id": "12345", "version": "v1.0", "configid": "67890" }
 */
router.get('/shell/model/:id/:version/:configid',getShellModel)

/**
 * @swagger
 * /repository/getStrategy:
 *   get:
 *     summary: Get strategies
 *     responses:
 *       200:
 *         description: Strategies retrieved successfully
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: "OK"
 *                 message:
 *                   type: array
 *                   items:
 *                     type: object
 *                     properties:
 *                       id:
 *                         type: string
 *                       name:
 *                         type: string
 */
router.get('/getStrategy',getStrategies);

/**
 * @swagger
 * /repository/training-results:
 *   get:
 *     summary: Get training results
 *     responses:
 *       200:
 *         description: Training results retrieved successfully
 *         content:
 *           application/json:
 *             schema:
 *               type: object
 *               properties:
 *                 status:
 *                   type: string
 *                   example: "OK"
 *                 message:
 *                   type: array
 *                   items:
 *                     type: object
 *                     properties:
 *                       id:
 *                         type: string
 *                       result:
 *                         type: string
 */
router.get('/training-results',trainingResults);

export default router;

// Implementation
async function getModels(req, res) {
	try {
		const data = await repositoryService.getModels();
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

async function availableModels(req, res) {
	try {
		const data = await repositoryService.availableModels();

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

async function downloadModel(req, res) {
	const model = req.body;
	try {
		const data = await repositoryService.downloadModel(model);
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

async function getShellModel(req, res) {
	const { params: { id,version,configid } = { id: null,version:null,configid:null } } = req;
	try {
		const data = await repositoryService.getShellModel(id,version,configid);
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

async function getStrategies(req, res) {
	try {
		const data = await repositoryService.getStrategies();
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

async function trainingResults(req, res) {
	try {
		const data = await repositoryService.trainingResults();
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
