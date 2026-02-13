import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

const apiService = {
  async uploadFile(file, inputType) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('input_type', inputType);

    const response = await axios.post(`${API_BASE_URL}/upload`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });

    return response.data;
  },

  async uploadMultipleFiles(files) {
    const formData = new FormData();
    files.forEach((file) => {
      formData.append('files', file);
    });

    const response = await axios.post(`${API_BASE_URL}/upload-multiple`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });

    return response.data;
  },

  async generateTestCases(data) {
    const response = await axios.post(`${API_BASE_URL}/generate`, data);
    return response.data;
  },

  async getTestCases(sessionId) {
    const response = await axios.get(`${API_BASE_URL}/testcases/${sessionId}`);
    return response.data;
  },

  async exportTestCases(sessionId, format = 'excel', includeMetadata = true) {
    const response = await axios.post(`${API_BASE_URL}/export`, {
      session_id: sessionId,
      format: format,
      include_metadata: includeMetadata,
    });

    return response.data;
  },

  async exportBDDFeatures(sessionId) {
    const response = await axios.post(`${API_BASE_URL}/export/bdd`, {
      session_id: sessionId
    });

    return response.data;
  },

  async deleteSession(sessionId) {
    const response = await axios.delete(`${API_BASE_URL}/session/${sessionId}`);
    return response.data;
  },

  async getHealth() {
    const response = await axios.get(`${API_BASE_URL}/health`);
    return response.data;
  },

  exportStepDefinitions: async (sessionId) => {
    const response = await fetch(`${API_BASE_URL}/export/step-definitions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        session_id: sessionId,
      }),
    });
  
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to export step definitions');
    }
  
    return await response.json();
  },
  
};

export default apiService;
