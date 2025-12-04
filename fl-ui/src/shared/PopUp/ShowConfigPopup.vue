<template>
    <div class="popup" v-if="visible">
      <div class="popup-content">
        <span class="close" @click="closePopup">&times;</span>
        <h3 class="popup-header">{{ data.header }}</h3>
        <div class="items">
          <table class="config-table">
            <thead>
              <tr>
                <th>{{ $t('overview.showPopupConfigNameColumn') }}</th>
                <th>{{ $t('overview.showPopupValueColumn') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(value, key) in data.content" :key="key">
                <td>{{ key }}</td>
                <td>{{ value }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </template>
  
  <script lang="ts">
  import { defineComponent } from 'vue';
  
  export default defineComponent({
    name: 'ConfigPopup',
    props: {
      visible: {
        type: Boolean,
        required: true
      },
      data: {
        type: Object,
        required: true
      }
    },
    methods: {
      closePopup() {
        this.$emit('close');
      }
    }
  });
  </script>
  
  <style scoped>
  .popup {
    display: flex;
    justify-content: center;
    align-items: center;
    position: fixed;
    z-index: 1;
    left: 0;
    top: 0;
    width: 100%;
    height: 100%;
    overflow: auto;
    background-color: rgba(0, 0, 0, 0.4);
  }
  .popup-header {
    color: #004AAD
  }
  .popup-content {
    background-color: #fefefe;
    margin: auto;
    padding: 20px;
    border: 1px solid #888;
    width: 80%;
    max-width: 600px;
    border-radius: 8px;
    height: 80%;
    overflow-y: auto;
  }
  
  .close {
    color: #aaa;
    float: right;
    font-size: 28px;
    font-weight: bold;
  }
  
  .close:hover,
  .close:focus {
    color: black;
    text-decoration: none;
    cursor: pointer;
  }
  
  .config-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 20px;
  }
  
  .config-table th,
  .config-table td {
    border: 1px solid #ddd;
    padding: 8px;
  }
  
  .config-table th {
    background-color: #f2f2f2;
    text-align: left;
  }

  .config-table td {
    text-align: left;
  }
  
  .config-table tr:nth-child(even) {
    background-color: #f9f9f9;
  }
  
  .config-table tr:hover {
    background-color: #ddd;
  }
  </style>