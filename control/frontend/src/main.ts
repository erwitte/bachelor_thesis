import { createApp } from 'vue';
import './style.css';
import App from './App.vue';
import axios from 'axios';

createApp(App).mount('#app')
export function setConfluenceParserInterval(interval: string) {
  axios.post('http://localhost:8000/parser/confluence/interval', { interval })
}

export function setSlackParserInterval(interval: string) {
  axios.post('http://localhost:8000/parser/slack/interval', { interval })
}

export async function startChatBot(){
  await axios.post('http://localhost:8000/chatbot/start');
}

export async function startConfluenceParser(){
  await axios.post('http://localhost:8000/parser/confluence/start');
}

export async function startSlackParser(){
  await axios.post('http://localhost:8000/parser/slack/start');
}

export async function fetchNegativeReactions() {
    const response = await axios.get('http://localhost:8000/reaction/negative');
    const reactionsData = response.data;
    return reactionsData.negative_reactions || [];
}

export async function fetchPositiveReactions() {
    const response = await axios.get('http://localhost:8000/reaction/positive');
    const reactionsData = response.data;
    return reactionsData.positive_reactions || [];
 }

 export async function deletePositiveReactions() {
    const response = await  axios.delete('http://localhost:8000/reaction/positive')
    return response.status;
 }

 export async function deleteNegativeReactions() {
    const response = await  axios.delete('http://localhost:8000/reaction/negative')
    return response.status;
 }

export async function postNegativeReaction(text:string, timestamp: number) {
    const dataToSend = {
        text: text,       // or just 'text' if variable name matches key
        timestamp: timestamp // or just 'timestamp'
      };

      const response = await axios.post('http://localhost:8000/reaction/negative', dataToSend, {
        headers: {
          'Content-Type': 'application/json' // Good practice to specify, though Axios often infers
        }
      });
    if (response.status !== 200) {
        console.error('Error posting negative reaction:', response.statusText);
    }
 }
 
 

