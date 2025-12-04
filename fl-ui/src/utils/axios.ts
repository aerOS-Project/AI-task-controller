import axios, { AxiosInstance, AxiosRequestConfig, AxiosError } from 'axios';
import constants from './constants';

// create an axios instance
const service: AxiosInstance = axios.create({
  baseURL: constants.baseURL_LOCAL,
  timeout: 15000, // request timeout
});

// request interceptor
service.interceptors.request.use(
  (config) => {
    // do something before request is sent
    return config;
  },
  (error: AxiosError) => {
    // do something with request error
    return Promise.reject(error);
  }
);

export default service;