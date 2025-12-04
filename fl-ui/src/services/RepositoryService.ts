import request from '@/utils/axios';
import constants from '@/utils/constants';

export default class RepositoryService {
  static async trainedConfiguration() {
    return request({
      url: '/repository/training-results',
      method: constants.METHOD_GET
    });
  }

  static async getAvailablesModels() {
    return request({
      url: '/repository/availableModels/',
      method: constants.METHOD_GET
    });
  }

  static async downloadModel(model: any) {
    return request({
      url: '/repository/downloadModel',
      method: constants.METHOD_POST,
      data: model,
      headers: {
        'Content-Type': constants.Application_Json,
        Accept: constants.Application_Json
      }
    });
  }

  static async modelShell(filename: string, fileversion: string, configid: string) {
    return request({
      url: `/repository/shell/model/${filename}/${fileversion}/${configid}`,
      method: constants.METHOD_GET
    });
  }

  static async getStrategies() {
    return request({
      url: '/repository/getStrategy',
      method: constants.METHOD_GET
    });
  }
}