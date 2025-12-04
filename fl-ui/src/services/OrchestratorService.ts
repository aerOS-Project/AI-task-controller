import request from '@/utils/axios';
import constants from '@/utils/constants';

export default class OrchestratorService {
  static async getPersistConfiguration() {
    return request({
      url: '/orchestrator/persistConfiguration',
      method: constants.METHOD_GET
    });
  }

  static async getShowConfiguration(data: any) {
    return request({
      url: '/orchestrator/showConfiguration',
      method: constants.METHOD_POST,
      data: data,
      headers: {
        'Content-Type': constants.Application_Json,
        Accept: constants.Application_Json
      }
    });
  }

  static async getModelsList() {
    return request({
      url: '/orchestrator/modelData',
      method: constants.METHOD_GET
    });
  }

  static async loadModelData() {
    return request({
      url: '/orchestrator/loadModelData',
      method: constants.METHOD_GET
    });
  }

  static async modelConfiguration(data: any) {
    return request({
      url: '/orchestrator/modelConfiguration',
      method: constants.METHOD_POST,
      data: data,
      headers: {
        'Content-Type': constants.Application_Json,
        Accept: constants.Application_Json
      }
    });
  }

  static async configurationByModel(modelName: string) {
    return request({
      url: `/orchestrator/configurationByModel/${modelName}`,
      method: constants.METHOD_GET
    });
  }

  static async updateConfiguration(data: any) {
    return request({
      url: '/orchestrator/updateConfiguration',
      method: constants.METHOD_POST,
      data: data,
      headers: {
        'Content-Type': constants.Application_Json,
        Accept: constants.Application_Json
      }
    });
  }

  static async startTrainingModel(model: any) {
    return request({
      url: '/orchestrator/startTrainingModel',
      method: constants.METHOD_POST,
      data: model,
      headers: {
        'Content-Type': constants.Application_Json,
        Accept: constants.Application_Json
      }
    });
  }

  static async callEnablers() {
    return request({
      url: '/orchestrator/callEnablers',
      method: constants.METHOD_GET
    });
  }

  static async trainedConfiguration2(configurationId: any) {
    return request({
      url: '/orchestrator/trainedConfiguration',
      method: constants.METHOD_POST,
      data: configurationId,
      headers: {
        'Content-Type': constants.Application_Json,
        Accept: constants.Application_Json
      }
    });
  }
}