import axios from 'axios';

const api = axios.create({
  baseURL: '',
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadImage = async (file) => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await axios.post('/upload-image', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

export const detectConstellation = async (file) => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await axios.post('/detect-constellation', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

export const getConstellations = async () => {
  const response = await api.get('/constellations');
  return response.data;
};

export const getConstellationById = async (id) => {
  const response = await api.get(`/constellation/${id}`);
  return response.data;
};

export const getPdfReportUrl = (detectionId) => {
  return `/download-report?detection_id=${detectionId}`;
};

export default api;
