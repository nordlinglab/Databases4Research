import csv
import pandas as pd

# Database information compiled from research
databases = [
    # Life Sciences & Medicine
    {
        "Database_Name": "PubMed",
        "URL": "https://pubmed.ncbi.nlm.nih.gov/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Open Access",
        "Coverage": "38+ million citations and abstracts from biomedical literature (1946-present)",
        "Description": "Free search engine accessing primarily the MEDLINE database of references and abstracts on life sciences and biomedical topics, maintained by the National Library of Medicine."
    },
    {
        "Database_Name": "PubMed Central (PMC)",
        "URL": "https://www.ncbi.nlm.nih.gov/pmc/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Open Access",
        "Coverage": "7+ million full-text journal articles (varies by journal)",
        "Description": "Free full-text archive of biomedical and life sciences journal literature at the U.S. National Institutes of Health's National Library of Medicine."
    },
    {
        "Database_Name": "MEDLINE (Ovid)",
        "URL": "https://www.nlm.nih.gov/medline/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Subscription",
        "Coverage": "38+ million references from 5,200+ journals (1946-present)",
        "Description": "Premier bibliographic database for medicine, containing citations and abstracts from medical journals covering all areas of medicine, nursing, dentistry, veterinary medicine, and allied health."
    },
    {
        "Database_Name": "Embase",
        "URL": "https://www.embase.com/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Subscription",
        "Coverage": "45+ million records from 8,500+ journals worldwide (1947-present)",
        "Description": "Comprehensive biomedical database with strong emphasis on drug research, pharmacology, toxicology, and clinical medicine. Includes content from journals, preprint servers, and conference papers."
    },
    {
        "Database_Name": "Cochrane Library",
        "URL": "https://www.cochranelibrary.com/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Freemium",
        "Coverage": "50,000+ systematic reviews and clinical trials",
        "Description": "Collection of databases providing high-quality, independent evidence to inform healthcare decision-making, including systematic reviews, clinical trials, and evidence-based medicine resources."
    },
    {
        "Database_Name": "CINAHL Complete",
        "URL": "https://www.ebsco.com/products/research-databases/cinahl-complete-database",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Subscription",
        "Coverage": "5,800+ journals with full text for 1,300+ (1937-present)",
        "Description": "Essential database for nursing and allied health research, covering nursing, biomedicine, health sciences librarianship, alternative/complementary medicine, and 17 allied health disciplines."
    },
    {
        "Database_Name": "PsycINFO",
        "URL": "https://www.apa.org/pubs/databases/psycinfo",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Subscription",
        "Coverage": "5+ million records from 2,600+ journals (1600s-present)",
        "Description": "World's largest resource of peer-reviewed literature in behavioral science and mental health, produced by the American Psychological Association, covering psychology, psychiatry, and related disciplines."
    },
    {
        "Database_Name": "Web of Science (SCI)",
        "URL": "https://www.webofscience.com/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Subscription",
        "Coverage": "21,000+ journals across 254 disciplines (1900-present)",
        "Description": "Multidisciplinary database indexing major science journals with citation tracking capabilities. Science Citation Index Expanded covers life sciences, biomedicine, and clinical medicine."
    },
    {
        "Database_Name": "Scopus",
        "URL": "https://www.scopus.com/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Subscription",
        "Coverage": "27,000+ journals, 195,000+ books (1970-present, some to 1823)",
        "Description": "Largest abstract and citation database of peer-reviewed literature covering life sciences, health sciences, physical sciences, and social sciences with citation tracking tools."
    },
    {
        "Database_Name": "BioMed Central",
        "URL": "https://www.biomedcentral.com/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Open Access",
        "Coverage": "300+ peer-reviewed journals in biology and medicine",
        "Description": "Open-access publisher of peer-reviewed biomedical research across biology, medicine, and health, making all articles immediately and permanently accessible online."
    },
    {
        "Database_Name": "Europe PMC",
        "URL": "https://europepmc.org/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Open Access",
        "Coverage": "43+ million publications including articles, preprints, and patents",
        "Description": "Free full-text platform providing access to worldwide life sciences and biomedical research, funded by major European research funders with text-mining tools and dataset links."
    },
    {
        "Database_Name": "bioRxiv",
        "URL": "https://www.biorxiv.org/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Open Access",
        "Coverage": "200,000+ preprints in biological sciences (2013-present)",
        "Description": "Preprint server for biology allowing researchers to share and discover new results before formal peer review, operated by Cold Spring Harbor Laboratory."
    },
    {
        "Database_Name": "Google Scholar",
        "URL": "https://scholar.google.com/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Free",
        "Coverage": "Estimated 389 million documents across all disciplines",
        "Description": "Free search engine indexing scholarly literature across disciplines including articles, theses, books, abstracts, and court opinions from academic publishers and repositories."
    },
    {
        "Database_Name": "BIOSIS Previews",
        "URL": "https://clarivate.com/products/scientific-and-academic-research/research-discovery-and-workflow-solutions/webofscience-platform/biosis-previews/",
        "Field": "Life Sciences & Medicine",
        "Access_Type": "Subscription",
        "Coverage": "22+ million records from 5,500+ sources (1926-present)",
        "Description": "Comprehensive index to life sciences and biomedical research literature from journals, meetings, books, and patents, covering pre-clinical research, methods, and experimental studies."
    },
    
    # Physical Sciences & Engineering
    {
        "Database_Name": "Web of Science (SCIE)",
        "URL": "https://www.webofscience.com/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "9,200+ journals in sciences and engineering (1900-present)",
        "Description": "Multidisciplinary citation database covering core science and engineering journals with powerful citation analysis tools for tracking research impact and identifying trends."
    },
    {
        "Database_Name": "Scopus",
        "URL": "https://www.scopus.com/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "27,000+ journals covering physical sciences and engineering",
        "Description": "Large abstract and citation database covering physics, chemistry, engineering, mathematics, and technology with comprehensive citation tracking and research metrics."
    },
    {
        "Database_Name": "Compendex (Engineering Village)",
        "URL": "https://www.elsevier.com/products/engineering-village/compendex",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "25+ million records from 5,000+ sources (1884-present)",
        "Description": "Most comprehensive engineering database covering chemical, civil, electrical, mechanical, mining, and petroleum engineering with citations from journals, conferences, and technical reports."
    },
    {
        "Database_Name": "Inspec (Engineering Village)",
        "URL": "https://www.elsevier.com/products/engineering-village/inspec",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "26+ million records from 4,000+ sources (1898-present)",
        "Description": "Leading database for physics, electrical engineering, electronics, communications, computer science, control engineering, and information technology literature."
    },
    {
        "Database_Name": "IEEE Xplore Digital Library",
        "URL": "https://ieeexplore.ieee.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "5+ million documents including journals, conferences, standards",
        "Description": "Premier resource for electrical engineering, computer science, and electronics literature, providing full-text access to IEEE journals, conference proceedings, and technical standards."
    },
    {
        "Database_Name": "ACM Digital Library",
        "URL": "https://dl.acm.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "700,000+ articles and 3,000+ conference proceedings (1947-present)",
        "Description": "Comprehensive collection of computing and information technology literature from the Association for Computing Machinery, covering computer science and related fields."
    },
    {
        "Database_Name": "arXiv.org",
        "URL": "https://arxiv.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Open Access",
        "Coverage": "2.4+ million preprints in physics, math, computer science (1991-present)",
        "Description": "Free distribution service and open-access archive for scholarly articles in physics, mathematics, computer science, quantitative biology, quantitative finance, and statistics."
    },
    {
        "Database_Name": "SciFinder",
        "URL": "https://scifinder.cas.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "150+ million chemical substances, 71+ million sequences, 74+ million patents",
        "Description": "Comprehensive chemical literature database covering chemistry, chemical engineering, biochemistry, and related sciences with substance and reaction searching capabilities."
    },
    {
        "Database_Name": "ScienceDirect",
        "URL": "https://www.sciencedirect.com/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "18+ million articles from 4,000+ journals and 40,000+ books",
        "Description": "Leading full-text platform for physical sciences and engineering from Elsevier, covering physics, chemistry, materials science, and all engineering disciplines."
    },
    {
        "Database_Name": "MathSciNet",
        "URL": "https://mathscinet.ams.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "4.3+ million items in mathematical sciences literature (1940-present)",
        "Description": "Searchable database of reviews, abstracts, and bibliographic information for mathematical sciences literature, maintained by the American Mathematical Society."
    },
    {
        "Database_Name": "SPIE Digital Library",
        "URL": "https://www.spiedigitallibrary.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "530,000+ technical papers on optics and photonics (1962-present)",
        "Description": "Comprehensive resource for optics, photonics, and imaging, providing full-text access to SPIE journals and the world's largest collection of optics and photonics conference proceedings."
    },
    {
        "Database_Name": "Reaxys",
        "URL": "https://www.reaxys.com/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Subscription",
        "Coverage": "110+ million organic, inorganic compounds and 50+ million reactions",
        "Description": "Chemical database providing comprehensive data on chemical substances, reactions, properties, and bioactivity, merging content from Beilstein, Gmelin, and patent databases."
    },
    {
        "Database_Name": "Directory of Open Access Journals (DOAJ)",
        "URL": "https://doaj.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Open Access",
        "Coverage": "32,300+ peer-reviewed journals with 8.7+ million articles",
        "Description": "Community-curated directory of open-access, peer-reviewed journals covering all disciplines including extensive engineering and physical sciences content."
    },
    {
        "Database_Name": "Zentralblatt MATH (zbMATH)",
        "URL": "https://zbmath.org/",
        "Field": "Physical Sciences & Engineering",
        "Access_Type": "Open Access",
        "Coverage": "4.5+ million entries in mathematics and applications (1826-present)",
        "Description": "Comprehensive abstracting and reviewing service for mathematics covering pure and applied mathematics, computer science, and mathematical applications in sciences."
    },
    
    # Social Sciences & Humanities
    {
        "Database_Name": "JSTOR",
        "URL": "https://www.jstor.org/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "12+ million academic articles from 3,000+ journals (1665-present)",
        "Description": "Interdisciplinary archive providing full-text access to scholarly journals, books, and primary sources across humanities, social sciences, and sciences with deep historical coverage."
    },
    {
        "Database_Name": "Project MUSE",
        "URL": "https://muse.jhu.edu/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "900+ journals and 90,000+ books from 200+ publishers",
        "Description": "Leading provider of digital humanities and social sciences content from university presses and scholarly societies, offering high-quality, peer-reviewed full-text publications."
    },
    {
        "Database_Name": "Web of Science (A&HCI, SSCI)",
        "URL": "https://www.webofscience.com/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "9,000+ journals in arts, humanities, social sciences (1900-present)",
        "Description": "Citation database covering leading journals in arts, humanities, and social sciences with Arts & Humanities Citation Index and Social Sciences Citation Index components."
    },
    {
        "Database_Name": "Academic Search Complete",
        "URL": "https://www.ebsco.com/products/research-databases/academic-search-complete",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "8,500+ full-text journals covering 170+ disciplines",
        "Description": "Comprehensive multidisciplinary database providing full text for peer-reviewed journals across social sciences, humanities, education, and general sciences."
    },
    {
        "Database_Name": "ProQuest Central",
        "URL": "https://www.proquest.com/products-services/ProQuest_Central.html",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "47,000+ sources including journals, dissertations, newspapers",
        "Description": "Largest multidisciplinary database covering 160+ subjects including social sciences, humanities, business, and education with diverse content types."
    },
    {
        "Database_Name": "MLA International Bibliography",
        "URL": "https://www.mla.org/Publications/MLA-International-Bibliography",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "3+ million records covering literature, language, linguistics (1926-present)",
        "Description": "Essential database for literature, language, linguistics, and folklore studies, indexing scholarly publications worldwide in modern languages, literatures, and literary theory."
    },
    {
        "Database_Name": "Humanities International Complete",
        "URL": "https://www.ebsco.com/products/research-databases/humanities-international-complete",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "2,900+ journals with full text for 1,900+",
        "Description": "Comprehensive humanities database with strong coverage of literature, philosophy, history, archaeology, music, art, and cultural studies including small press and literary journals."
    },
    {
        "Database_Name": "ProQuest Dissertations & Theses Global",
        "URL": "https://www.proquest.com/products-services/pqdtglobal.html",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "5+ million dissertations and theses from 1743-present",
        "Description": "World's most comprehensive collection of dissertations and theses from around the world, essential for accessing cutting-edge research across all academic disciplines."
    },
    {
        "Database_Name": "SAGE Journals",
        "URL": "https://journals.sagepub.com/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "1,200+ peer-reviewed journals covering social sciences and humanities",
        "Description": "Leading publisher of social science and humanities journals covering sociology, psychology, political science, education, communication, and related fields."
    },
    {
        "Database_Name": "Scopus",
        "URL": "https://www.scopus.com/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "8,000+ social sciences and humanities journals",
        "Description": "Large abstract and citation database covering social sciences, arts, and humanities with citation tracking, author profiles, and research metrics."
    },
    {
        "Database_Name": "Anthropology Plus",
        "URL": "https://www.ebsco.com/products/research-databases/anthropology-plus",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "2.4+ million records in anthropology and related fields",
        "Description": "Comprehensive anthropology database combining Anthropological Literature and Anthropological Index Online, covering archaeology, cultural anthropology, and ethnology."
    },
    {
        "Database_Name": "PhilPapers",
        "URL": "https://philpapers.org/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Open Access",
        "Coverage": "2.9+ million entries in philosophy and related fields",
        "Description": "Comprehensive index and bibliography of philosophy maintained by the philosophy community, monitoring all sources of research content with many free full-text links."
    },
    {
        "Database_Name": "Google Scholar",
        "URL": "https://scholar.google.com/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Free",
        "Coverage": "389+ million documents across all academic disciplines",
        "Description": "Free search engine for scholarly literature including peer-reviewed papers, theses, books, abstracts across all disciplines with citation tracking capabilities."
    },
    {
        "Database_Name": "Oxford Academic",
        "URL": "https://academic.oup.com/",
        "Field": "Social Sciences & Humanities",
        "Access_Type": "Subscription",
        "Coverage": "450+ journals and thousands of books from Oxford University Press",
        "Description": "Premier academic publisher's platform providing access to journals, handbooks, and scholarly books across humanities, social sciences, law, and sciences."
    },
    
    # Environmental & Earth Sciences
    {
        "Database_Name": "GeoRef",
        "URL": "https://www.americangeosciences.org/information/georef",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "4.4+ million references in geosciences (1666-present for North America)",
        "Description": "Most comprehensive database for geoscience literature covering geology, geophysics, geochemistry, paleontology, oceanography, hydrogeology, and environmental geology."
    },
    {
        "Database_Name": "GEOBASE",
        "URL": "https://www.elsevier.com/products/engineering-village/content/geobase",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "3+ million abstracts in earth sciences and ecology",
        "Description": "Multidisciplinary database covering earth sciences, human and physical geography, environmental sciences, oceanography, geomechanics, pollution, and nature conservation."
    },
    {
        "Database_Name": "Web of Science (SCI)",
        "URL": "https://www.webofscience.com/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "21,000+ journals covering environmental and earth sciences",
        "Description": "Citation database providing comprehensive coverage of environmental sciences, geology, geography, and ecology journals with powerful citation analysis tools."
    },
    {
        "Database_Name": "Scopus",
        "URL": "https://www.scopus.com/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "27,000+ journals including environmental and earth sciences",
        "Description": "Large citation database covering environmental science, earth sciences, ecology, and geography with citation tracking and research analytics."
    },
    {
        "Database_Name": "GreenFILE",
        "URL": "https://www.ebsco.com/products/research-databases/greenfile",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Freemium",
        "Coverage": "625,000+ records covering environmental issues",
        "Description": "Environmental database focusing on human impact on ecology, covering climate change, green building, pollution, sustainable agriculture, renewable energy, and recycling."
    },
    {
        "Database_Name": "ProQuest Natural Sciences Database",
        "URL": "https://www.proquest.com/products-services/natscience_ft.html",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "5,000+ titles covering natural and environmental sciences",
        "Description": "Comprehensive database covering natural sciences, biology, ecology, environmental sciences with scholarly journals, trade journals, technical reports, and conference proceedings."
    },
    {
        "Database_Name": "NASA Earthdata",
        "URL": "https://www.earthdata.nasa.gov/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Open Access",
        "Coverage": "Petabytes of Earth observation data from 1960s-present",
        "Description": "Free access to NASA's comprehensive Earth science data collections covering atmosphere, oceans, land, ice, climate with powerful visualization and analysis tools."
    },
    {
        "Database_Name": "Environment Complete",
        "URL": "https://www.ebsco.com/products/research-databases/environment-complete",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "3+ million records from 2,200+ domestic and international titles",
        "Description": "Comprehensive environmental sciences database covering agricultural biotechnology, ecosystem ecology, energy, environmental law, pollution, waste management, and sustainability."
    },
    {
        "Database_Name": "GeoScienceWorld",
        "URL": "https://www.geoscienceworld.org/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "80+ journals and 6,000+ books from earth science societies",
        "Description": "Premier earth sciences publishing platform providing access to peer-reviewed journals and books from leading geological and earth science societies worldwide."
    },
    {
        "Database_Name": "EarthArXiv",
        "URL": "https://eartharxiv.org/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Open Access",
        "Coverage": "5,000+ preprints in earth sciences (2017-present)",
        "Description": "Open-access preprint server for Earth science research, allowing rapid dissemination of research findings before formal peer review across all earth science domains."
    },
    {
        "Database_Name": "ESS Open Archive",
        "URL": "https://essopenarchive.org/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Open Access",
        "Coverage": "5,000+ preprints in earth, space, and environmental sciences",
        "Description": "Community preprint server accelerating open discovery in Earth, environmental, and space sciences, hosted by the American Geophysical Union."
    },
    {
        "Database_Name": "USGS Publications Warehouse",
        "URL": "https://pubs.usgs.gov/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Open Access",
        "Coverage": "150,000+ publications from U.S. Geological Survey (1879-present)",
        "Description": "Comprehensive collection of USGS scientific publications including research papers, maps, data releases covering geology, hydrology, biology, and geography."
    },
    {
        "Database_Name": "EPA HERO Database",
        "URL": "https://hero.epa.gov/",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Open Access",
        "Coverage": "600,000+ scientific studies used in EPA assessments",
        "Description": "Health and Environmental Research Online database containing studies used by EPA for developing regulations and risk assessments related to environmental health."
    },
    {
        "Database_Name": "Agricultural & Environmental Science Database",
        "URL": "https://www.proquest.com/products-services/ag-environmental-sci.html",
        "Field": "Environmental & Earth Sciences",
        "Access_Type": "Subscription",
        "Coverage": "6,000+ journals covering agriculture and environmental sciences",
        "Description": "Comprehensive database covering agricultural sciences, environmental sciences, climate change, soil sciences, toxicology, and water resources with full-text access."
    },
    
    # Economics & Business
    {
        "Database_Name": "Business Source Complete",
        "URL": "https://www.ebsco.com/products/research-databases/business-source-complete",
        "Field": "Economics & Business",
        "Access_Type": "Subscription",
        "Coverage": "4,700+ full-text journals covering business disciplines (1886-present)",
        "Description": "Premier business research database covering all business disciplines including management, economics, finance, accounting, international business with company profiles and industry reports."
    },
    {
        "Database_Name": "EconLit",
        "URL": "https://www.aeaweb.org/econlit/",
        "Field": "Economics & Business",
        "Access_Type": "Subscription",
        "Coverage": "3+ million records covering economics literature (1886-present)",
        "Description": "Comprehensive index to economic literature produced by the American Economic Association, covering journal articles, books, dissertations, and working papers in all economics fields."
    },
    {
        "Database_Name": "JSTOR",
        "URL": "https://www.jstor.org/",
        "Field": "Economics & Business",
        "Access_Type": "Subscription",
        "Coverage": "1,000+ economics and business journals with historical depth",
        "Description": "Interdisciplinary archive with extensive coverage of economics and business journals, providing access to complete back issues with moving wall for recent content."
    },
    {
        "Database_Name": "Scopus",
        "URL": "https://www.scopus.com/",
        "Field": "Economics & Business",
        "Access_Type": "Subscription",
        "Coverage": "7,000+ journals in economics, business, and management",
        "Description": "Large abstract and citation database covering economics, business, and management literature with citation tracking and research metrics."
    },
    {
        "Database_Name": "Web of Science (SSCI)",
        "URL": "https://www.webofscience.com/",
        "Field": "Economics & Business",
        "Access_Type": "Subscription",
        "Coverage": "3,500+ journals in economics and business (1900-present)",
        "Description": "Citation database providing comprehensive coverage of economics and business journals with powerful citation analysis for tracking research impact."
    },
    {
        "Database_Name": "Factiva",
        "URL": "https://www.dowjones.com/professional/factiva/",
        "Field": "Economics & Business",
        "Access_Type": "Subscription",
        "Coverage": "33,000+ sources including news, company, and industry information",
        "Description": "Global business news and information database providing access to news articles, company reports, market research, and financial data in 28 languages."
    },
    {
        "Database_Name": "Bloomberg Terminal",
        "URL": "https://www.bloomberg.com/professional/solution/bloomberg-terminal/",
        "Field": "Economics & Business",
        "Access_Type": "Subscription",
        "Coverage": "Comprehensive real-time financial data, news, and analytics",
        "Description": "Premier financial information platform providing real-time market data, news, trading capabilities, and analytical tools used by financial professionals worldwide."
    },
    {
        "Database_Name": "FRED (Federal Reserve Economic Data)",
        "URL": "https://fred.stlouisfed.org/",
        "Field": "Economics & Business",
        "Access_Type": "Open Access",
        "Coverage": "819,000+ economic time series from 110+ sources",
        "Description": "Free comprehensive economic database from Federal Reserve Bank of St. Louis providing U.S. and international economic data including GDP, employment, interest rates, and prices."
    },
    {
        "Database_Name": "NBER Working Papers",
        "URL": "https://www.nber.org/papers",
        "Field": "Economics & Business",
        "Access_Type": "Open Access",
        "Coverage": "30,000+ working papers from leading economists (1973-present)",
        "Description": "Free access to working papers from the National Bureau of Economic Research, providing cutting-edge economic research before formal publication."
    },
    {
        "Database_Name": "World Bank Data",
        "URL": "https://data.worldbank.org/",
        "Field": "Economics & Business",
        "Access_Type": "Open Access",
        "Coverage": "16,000+ development indicators for 217+ economies",
        "Description": "Free comprehensive database of development data including World Development Indicators covering economic, social, environmental, and financial statistics globally."
    },
    {
        "Database_Name": "IMF Data & Publications",
        "URL": "https://www.imf.org/en/Data",
        "Field": "Economics & Business",
        "Access_Type": "Open Access",
        "Coverage": "34+ million economic time series from 189+ countries",
        "Description": "Free access to International Monetary Fund's extensive macroeconomic data, publications, and country reports covering international finance and economic statistics."
    },
    {
        "Database_Name": "OECD iLibrary",
        "URL": "https://www.oecd-ilibrary.org/",
        "Field": "Economics & Business",
        "Access_Type": "Freemium",
        "Coverage": "20,000+ books, papers, and statistics from OECD",
        "Description": "Digital library of OECD publications, datasets, and statistical databases covering economics, education, environment, and social issues for member countries."
    },
    {
        "Database_Name": "IDEAS/RePEc",
        "URL": "https://ideas.repec.org/",
        "Field": "Economics & Business",
        "Access_Type": "Open Access",
        "Coverage": "4+ million research items in economics including 1.1+ million with downloads",
        "Description": "World's largest collection of economics research including articles, books, chapters, and working papers with extensive author and citation information."
    },
    {
        "Database_Name": "Statista",
        "URL": "https://www.statista.com/",
        "Field": "Economics & Business",
        "Access_Type": "Freemium",
        "Coverage": "1+ million statistics on 80,000+ topics from 22,500+ sources",
        "Description": "Statistical portal providing market data, consumer surveys, industry studies, and demographic information across business, finance, politics, and society."
    },
    
    # Legal & Policy
    {
        "Database_Name": "Westlaw",
        "URL": "https://legal.thomsonreuters.com/en/products/westlaw",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "40,000+ databases including 1 billion+ documents",
        "Description": "Comprehensive legal research platform providing access to U.S. federal and state case law, statutes, regulations, legal journals, treatises, and news with AI-powered research tools."
    },
    {
        "Database_Name": "Lexis+ (formerly LexisNexis)",
        "URL": "https://www.lexisnexis.com/en-us/products/lexis-plus.page",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "100+ billion documents including case law, statutes, regulations",
        "Description": "Leading legal research platform offering comprehensive U.S. and international legal content including case law, statutes, regulations, legal journals, and business information."
    },
    {
        "Database_Name": "Bloomberg Law",
        "URL": "https://pro.bloomberglaw.com/",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "Comprehensive legal research integrated with business intelligence",
        "Description": "Legal research platform combining legal content with Bloomberg's business intelligence, offering case law, statutes, dockets, practice tools, and news."
    },
    {
        "Database_Name": "HeinOnline",
        "URL": "https://home.heinonline.org/",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "190+ million pages including 3,000+ law journals (1788-present)",
        "Description": "Premier legal research database providing image-based PDFs of law journals, treaties, case law, federal documents, and historical legal materials with comprehensive historical coverage."
    },
    {
        "Database_Name": "ProQuest Congressional",
        "URL": "https://www.proquest.com/products-services/ProQuest_Congressional.html",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "Complete congressional publications from 1789-present",
        "Description": "Comprehensive database of U.S. Congressional information including bills, laws, hearings, committee reports, Congressional Record, and historical congressional documents."
    },
    {
        "Database_Name": "ProQuest Legislative Insight",
        "URL": "https://www.proquest.com/products-services/legislativeinsight.html",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "Compiled legislative histories for U.S. public laws",
        "Description": "Provides thoroughly researched federal legislative histories including full text of laws, related bills, Congressional Record excerpts, hearings, and reports."
    },
    {
        "Database_Name": "PAIS Index",
        "URL": "https://about.proquest.com/en/products-services/pais/",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "700,000+ records covering public policy literature (1914-present)",
        "Description": "Leading index to public affairs and policy literature covering political, economic, social, and public policy issues from academic and grey literature sources."
    },
    {
        "Database_Name": "Policy File Index",
        "URL": "https://www.proquest.com/products-services/policy_file_index.html",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "75,000+ reports from 350+ think tanks and research organizations",
        "Description": "Database of U.S. public policy research papers and reports from think tanks, advocacy organizations, and research institutions across all policy areas."
    },
    {
        "Database_Name": "govinfo",
        "URL": "https://www.govinfo.gov/",
        "Field": "Legal & Policy",
        "Access_Type": "Open Access",
        "Coverage": "Official U.S. government publications from 1789-present",
        "Description": "Official system providing free access to U.S. government information including Congressional publications, Federal Register, Code of Federal Regulations, and Supreme Court decisions."
    },
    {
        "Database_Name": "Caselaw Access Project",
        "URL": "https://case.law/",
        "Field": "Legal & Policy",
        "Access_Type": "Open Access",
        "Coverage": "6.5+ million U.S. court decisions from 1658-2018",
        "Description": "Free online collection of all published U.S. court cases digitized by Harvard Law School Library, making centuries of American case law accessible."
    },
    {
        "Database_Name": "Google Scholar (Legal)",
        "URL": "https://scholar.google.com/",
        "Field": "Legal & Policy",
        "Access_Type": "Free",
        "Coverage": "U.S. federal and state case law, legal journals, and articles",
        "Description": "Free search engine providing access to U.S. case law from federal and state courts, legal journals, and law reviews with citation analysis."
    },
    {
        "Database_Name": "Oyez.org",
        "URL": "https://www.oyez.org/",
        "Field": "Legal & Policy",
        "Access_Type": "Open Access",
        "Coverage": "All U.S. Supreme Court cases with oral arguments (1955-present)",
        "Description": "Free multimedia archive of Supreme Court cases featuring audio of oral arguments, written transcripts, case summaries, and voting records for all Supreme Court cases."
    },
    {
        "Database_Name": "CQ Press Library",
        "URL": "https://library.cqpress.com/",
        "Field": "Legal & Policy",
        "Access_Type": "Subscription",
        "Coverage": "Comprehensive political and policy reference resources",
        "Description": "Collection of authoritative resources on American politics, policy, and government including CQ Researcher, political handbooks, and historical documents."
    },
    {
        "Database_Name": "ICPSR",
        "URL": "https://www.icpsr.umich.edu/",
        "Field": "Legal & Policy",
        "Access_Type": "Freemium",
        "Coverage": "750,000+ files of social science and policy research data",
        "Description": "Inter-university Consortium for Political and Social Research providing access to extensive collection of social science data including surveys, administrative records, and policy datasets."
    }
]

# Create DataFrame and save to CSV
df = pd.DataFrame(databases)

# Ensure proper column order
df = df[['Database_Name', 'URL', 'Field', 'Access_Type', 'Coverage', 'Description']]

# Sort by Field then by Database Name for better organization
df = df.sort_values(['Field', 'Database_Name'])

# Save to CSV
output_path = '/home/ubuntu/databases_academic_by_field.csv'
df.to_csv(output_path, index=False, encoding='utf-8')

print(f"Successfully created CSV with {len(df)} databases")
print(f"\nDatabases per field:")
print(df['Field'].value_counts().sort_index())
print(f"\nOpen Access/Free databases per field:")
for field in df['Field'].unique():
    field_df = df[df['Field'] == field]
    open_count = len(field_df[field_df['Access_Type'].isin(['Open Access', 'Free', 'Freemium'])])
    print(f"{field}: {open_count} open/free databases")
print(f"\nFile saved to: {output_path}")

