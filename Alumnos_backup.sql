--
-- PostgreSQL database dump
--

-- Dumped from database version 17.5
-- Dumped by pg_dump version 17.5

-- Started on 2025-08-08 18:29:01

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 217 (class 1259 OID 16404)
-- Name: Estudiantes; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."Estudiantes" (
    "ID" integer NOT NULL,
    "Nombre" character varying(50) NOT NULL,
    "Apellidos" character varying(50) NOT NULL,
    "Edad" integer NOT NULL,
    "Carrera" character varying(100) NOT NULL,
    "Universidad" character varying(100) NOT NULL
);


ALTER TABLE public."Estudiantes" OWNER TO postgres;

--
-- TOC entry 4888 (class 0 OID 16404)
-- Dependencies: 217
-- Data for Name: Estudiantes; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public."Estudiantes" ("ID", "Nombre", "Apellidos", "Edad", "Carrera", "Universidad") FROM stdin;
2	Eduardo	Paz	20	Ingeniería en Sistemas	UMG
3	Giovani	Aldana	19	Ciencias Jurídicas	USAC
1	Erick	García	23	Ingeniería Industrial	UVG
4	Gerardo	Vásquez	21	Ingeniería en Sistemas	UMG
5	Marcos	Zaragosa	21	Ingeniería en Sistemas	USAC
6	Omar	Orellana	22	Administración	UMG
\.


--
-- TOC entry 4742 (class 2606 OID 16408)
-- Name: Estudiantes Estudiantes_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Estudiantes"
    ADD CONSTRAINT "Estudiantes_pkey" PRIMARY KEY ("ID");


-- Completed on 2025-08-08 18:29:01

--
-- PostgreSQL database dump complete
--

