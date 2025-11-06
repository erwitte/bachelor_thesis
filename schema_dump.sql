--
-- PostgreSQL database dump
--

-- Dumped from database version 17.4 (Debian 17.4-1.pgdg120+2)
-- Dumped by pg_dump version 17.4 (Debian 17.4-1.pgdg120+2)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: public; Type: SCHEMA; Schema: -; Owner: postgres
--

-- *not* creating schema, since initdb creates it


ALTER SCHEMA public OWNER TO postgres;

--
-- Name: SCHEMA public; Type: COMMENT; Schema: -; Owner: postgres
--

COMMENT ON SCHEMA public IS '';


--
-- Name: vector; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA public;


--
-- Name: EXTENSION vector; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION vector IS 'vector data type and ivfflat and hnsw access methods';


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: SlackQA; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."SlackQA" (
    id integer NOT NULL,
    question text NOT NULL,
    answer text NOT NULL,
    "createdAt" double precision NOT NULL,
    embedding public.vector(1536) NOT NULL,
    image character varying
);


ALTER TABLE public."SlackQA" OWNER TO postgres;

--
-- Name: SlackQA_gemini; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."SlackQA_gemini" (
    id integer,
    question text,
    answer text,
    "createdAt" double precision,
    image character varying,
    embedding public.vector(3072)
);


ALTER TABLE public."SlackQA_gemini" OWNER TO postgres;

--
-- Name: SlackQA_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."SlackQA_id_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."SlackQA_id_seq" OWNER TO postgres;

--
-- Name: SlackQA_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."SlackQA_id_seq" OWNED BY public."SlackQA".id;


--
-- Name: SlackQA_jinaai; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."SlackQA_jinaai" (
    id integer,
    question text,
    answer text,
    "createdAt" double precision,
    image character varying,
    embedding public.vector(768)
);


ALTER TABLE public."SlackQA_jinaai" OWNER TO postgres;

--
-- Name: SlackQA_openai_large; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."SlackQA_openai_large" (
    id integer,
    question text,
    answer text,
    "createdAt" double precision,
    image character varying,
    embedding public.vector(3072)
);


ALTER TABLE public."SlackQA_openai_large" OWNER TO postgres;

--
-- Name: confluence_db_entry; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.confluence_db_entry (
    id integer NOT NULL,
    text character varying NOT NULL,
    "createdAt" double precision NOT NULL,
    embedding public.vector(1536) NOT NULL,
    confluence_id integer NOT NULL
);


ALTER TABLE public.confluence_db_entry OWNER TO postgres;

--
-- Name: confluence_db_entry_gemini; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.confluence_db_entry_gemini (
    id integer,
    text character varying,
    "createdAt" double precision,
    confluence_id integer,
    embedding public.vector(3072)
);


ALTER TABLE public.confluence_db_entry_gemini OWNER TO postgres;

--
-- Name: confluence_db_entry_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.confluence_db_entry_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.confluence_db_entry_id_seq OWNER TO postgres;

--
-- Name: confluence_db_entry_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.confluence_db_entry_id_seq OWNED BY public.confluence_db_entry.id;


--
-- Name: confluence_db_entry_jinaai; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.confluence_db_entry_jinaai (
    id integer,
    text character varying,
    "createdAt" double precision,
    confluence_id integer,
    embedding public.vector(768)
);


ALTER TABLE public.confluence_db_entry_jinaai OWNER TO postgres;

--
-- Name: confluence_db_entry_openai_large; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.confluence_db_entry_openai_large (
    id integer,
    text character varying,
    "createdAt" double precision,
    confluence_id integer,
    embedding public.vector(3072)
);


ALTER TABLE public.confluence_db_entry_openai_large OWNER TO postgres;

--
-- Name: reactions_negative; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.reactions_negative (
    text character varying,
    "timestamp" integer
);


ALTER TABLE public.reactions_negative OWNER TO postgres;

--
-- Name: reactions_positive; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.reactions_positive (
    text character varying,
    "timestamp" integer
);


ALTER TABLE public.reactions_positive OWNER TO postgres;

--
-- Name: SlackQA id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."SlackQA" ALTER COLUMN id SET DEFAULT nextval('public."SlackQA_id_seq"'::regclass);


--
-- Name: confluence_db_entry id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.confluence_db_entry ALTER COLUMN id SET DEFAULT nextval('public.confluence_db_entry_id_seq'::regclass);


--
-- Name: SlackQA SlackQA_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."SlackQA"
    ADD CONSTRAINT "SlackQA_pkey" PRIMARY KEY (id);


--
-- Name: confluence_db_entry confluence_db_entry_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.confluence_db_entry
    ADD CONSTRAINT confluence_db_entry_pkey PRIMARY KEY (id);


--
-- Name: SCHEMA public; Type: ACL; Schema: -; Owner: postgres
--

REVOKE USAGE ON SCHEMA public FROM PUBLIC;


--
-- PostgreSQL database dump complete
--

