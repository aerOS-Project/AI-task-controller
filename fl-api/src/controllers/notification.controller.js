import express from 'express';
import logger from '../config/winston';

import CustomError from '../utils/CustomError';

import variables from '../utils/variables';

import wsSocket from '../utils/wsSocket';
const webSocket = new wsSocket(3010);

const router = express.Router();

// routes
/**
 * @swagger
 * /notification:
 *   post:
 *     summary: Send notification to the UI
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               model_name:
 *                 type: string
 *                 example: "Model 1"
 *               model_version:
 *                 type: string
 *                 example: "v1.0"
 *               round:
 *                 type: integer
 *                 example: 1
 *     responses:
 *       200:
 *         description: Message sent to the UI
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
 *                   example: "Message sent to UI"
 */
router.post('/', uiNotification);

/**
 * @swagger
 * /notification/errorNotification:
 *   post:
 *     summary: Send error notification
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             properties:
 *               error_message:
 *                 type: string
 *                 example: "Model error"
 *     responses:
 *       200:
 *         description: Error notification sent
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
 *                   example: "Error notification sent"
 */
router.post('/errorNotification', errorNotification);


export default router;

// Implementation
async function uiNotification(req, res){
    const bodyMsg = req.body

    try {
        const { socket } = webSocket;

        const data = {
            'type': 'SUCCESS',
            'model_name': bodyMsg.model_name,
            'model_version': bodyMsg.model_version,
            'round': bodyMsg.round
        }
        const message = `${data.type},${data.model_name},${data.model_version},${data.round}`;

		socket.send(message);

        return res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: 'Message sended to UI'
		});

    } catch (error) {
        logger.error(error);
        if (error instanceof CustomError) {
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
    // return null;
}

async function errorNotification(req, res){
    const bodyMsg = req.body
    try {

        const { socket } = webSocket;

        const data = {
            'type': bodyMsg.type,
            'component': bodyMsg.id,
            'message': bodyMsg.message,
            'additionalInfo': bodyMsg.additionalInfo
        }
        const message = `${data.type},${data.component},${data.message},${data.additionalInfo}`;
		socket.send(message);

        return res.status(variables.CORRECT_REQUEST).json({
			status: 'OK',
			message: 'Message sended to UI'
		});

    } catch (error) {
        logger.error(error);
        if (error instanceof CustomError) {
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
    //return null;
}
