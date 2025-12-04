<template>
    <div class="log-viewer">
      <table class="log-table">
        <thead>
          <tr>
            <th>{{$t('overview.logTitle')}}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(log, index) in logs" :key="index" class="log-entry">
            <td>{{ log }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </template>
  
  <script lang="ts">
  import { defineComponent } from 'vue';
  
  export default defineComponent({
    name: 'LogViewer',
    props: {
      logs: {
        type: Array,
        required: true
      }
    }
  });
  </script>
  
  <style scoped>
  thead tr th{
    color: #004AAD;
  }
  .log-table {
    width: 100%;
    border-collapse: collapse;
    
  }
  
  .log-table th,
  .log-table td {
    border: 1px solid #ddd;
    padding: 8px;
  }
  
  .log-table th {
    background-color: #f2f2f2;
    text-align: center;
  }
  .log-table td {
    text-align: left;
  }
  
  </style>