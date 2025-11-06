<template>
  <div class="container">
    <div class="column left">
      <h1>Confluence Parser</h1>
      <button @click="startConfluenceParser">Start Parser manuell</button>
      <br>
      <br>
      <select v-model="confluenceParserInterval">
        <option v-for="parser in parsers" :key="parser" :value="parser">
          {{ parser }}
        </option>
      </select>
      <br>
      <button @click="setConfluenceParserInterval(confluenceParserInterval)">Intervall speichern</button>
    </div>

    <div class="column middle">
      <h1>Slack Chatbot</h1>
      <button @click="startChatBot">Start Chatbot</button>
      <br>
      <br>
      <h2> Fragen mit positiver Reaktion</h2>
      <div class="question-box">
        <div class="question" v-for="reaction in positiveReactions" :key="index">
          <div class="date">{{ reaction.timestamp }}</div>
          <div class="text">{{ reaction.text }}</div>
      </div>
    </div>
    <br>
    <button @click="handleDeletePositiveReactions">clear</button>

    <h2> Fragen mit negativer Reaktion</h2>
      <div class="question-box">
        <div class="question" v-for="reaction in negativeReactions" :key="index">
          <div class="date">{{ reaction.timestamp }}</div>
          <div class="text">{{ reaction.text }}</div>
      </div>
    </div>
    <br>
    <button @click="handleDeleteNegativeReactions">clear</button>

    </div>

    <div class="column right">
      <h1>Slack Parser</h1>
      <button @click="startSlackParser">Start Parser manuell</button>
      <br>
      <br>
      <select v-model="slackParserInterval">
        <option v-for="parser in parsers" :key="parser" :value="parser">
          {{ parser }}
        </option>
      </select>
      <br>
      <button @click="setSlackParserInterval(slackParserInterval)">Intervall speichern</button>
    </div>
  </div>
</template>

<script>
import { load } from 'cheerio';
import {
  fetchPositiveReactions,
  fetchNegativeReactions,
  deletePositiveReactions,
  deleteNegativeReactions,
  startChatBot,
  startConfluenceParser,
  startSlackParser,
  setConfluenceParserInterval,
  setSlackParserInterval
} from './main.ts';

export default {
  data() {
    return {
      parsers: ["täglich", "wöchentlich", "monatlich", "aus"],
      positiveReactions: [],
      negativeReactions: [],
    };
  },
  methods: {
    setConfluenceParserInterval(interval) {
      setConfluenceParserInterval(interval);
    },
    setSlackParserInterval(interval) {
      setSlackParserInterval(interval);
    },
    async startChatBot(){
      await startChatBot();
    },
    async startConfluenceParser(){
      await startConfluenceParser();
    },
    async startSlackParser(){
      await startSlackParser();
    },
    async handleDeletePositiveReactions() {
      const success = await deletePositiveReactions();
      if (success !== 200) {
        alert("Fehler beim Löschen der positiven Reaktionen.");
        return;
      }
      this.loadPositiveReactions();
    },
    async handleDeleteNegativeReactions() {
      const success = await deleteNegativeReactions();
      if (success !== 200) {
        alert("Fehler beim Löschen der negativen Reaktionen.");
        return;
      }
      this.loadNegativeReactions();
    },
    async loadPositiveReactions() {
      this.positiveReactions = await fetchPositiveReactions();
      console.log("Fetched positive reactions:", this.positiveReactions);
      for (const reaction of this.positiveReactions) {
        reaction.timestamp = this.formatUnixTimestampToDate(reaction.timestamp);
      }
    },
    async loadNegativeReactions() {
      this.negativeReactions = await fetchNegativeReactions();
      console.log("Fetched negative reactions:", this.negativeReactions);
      for (const reaction of this.negativeReactions) {
        reaction.timestamp = this.formatUnixTimestampToDate(reaction.timestamp);
      }
    },
    async fetchAllReactions() {
      console.log("Refreshing all reactions...");
      await Promise.all([
        this.loadPositiveReactions(),
        this.loadNegativeReactions()
     ]);
    },
    formatUnixTimestampToDate(unixTimestamp) {
      if (!unixTimestamp && unixTimestamp !== 0) { // Handle null, undefined, and ensure 0 is processed if valid
        return 'N/A'; // Or some placeholder
      }
      const dateObject = new Date(unixTimestamp * 1000);

      const year = dateObject.getFullYear();
      const month = ('0' + (dateObject.getMonth() + 1)).slice(-2); // Pads with '0' if needed
      const day = ('0' + dateObject.getDate()).slice(-2);      // Pads with '0' if needed
      return `${year}-${month}-${day}`; // Example: 2023-03-15
    },
  },
    async created() {
      console.log("App component created. Fetching initial reactions...");
      await this.fetchAllReactions();

      this.refreshTimerId = setInterval(this.fetchAllReactions, 5000);
  },
};
</script>