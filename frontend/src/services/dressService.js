import apiClient from './api';

export const dressService = {
  // Get all dresses
  getAllDresses: async (featured = null) => {
    try {
      const params = featured !== null ? { featured } : {};
      const response = await apiClient.get('/dresses', { params });
      return response.data;
    } catch (error) {
      console.error('Error fetching dresses:', error);
      throw new Error('Failed to fetch dresses');
    }
  },

  // Get dress by ID
  getDressById: async (id) => {
    try {
      const response = await apiClient.get(`/dresses/${id}`);
      return response.data;
    } catch (error) {
      console.error('Error fetching dress:', error);
      throw new Error('Failed to fetch dress details');
    }
  },

  // Create new dress (admin functionality)
  createDress: async (dressData) => {
    try {
      const response = await apiClient.post('/dresses', dressData);
      return response.data;
    } catch (error) {
      console.error('Error creating dress:', error);
      throw new Error('Failed to create dress');
    }
  },

  // Update dress (admin functionality)
  updateDress: async (id, dressData) => {
    try {
      const response = await apiClient.put(`/dresses/${id}`, dressData);
      return response.data;
    } catch (error) {
      console.error('Error updating dress:', error);
      throw new Error('Failed to update dress');
    }
  },

  // Delete dress (admin functionality)
  deleteDress: async (id) => {
    try {
      const response = await apiClient.delete(`/dresses/${id}`);
      return response.data;
    } catch (error) {
      console.error('Error deleting dress:', error);
      throw new Error('Failed to delete dress');
    }
  }
};