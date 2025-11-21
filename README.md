# Database Catalog for Scientific Information Retrieval

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![GitHub](https://img.shields.io/badge/GitHub-nordlinglab%2FDatabases4Research-green.svg)](https://github.com/nordlinglab/Databases4Research)
[![Databases](https://img.shields.io/badge/Databases-146-orange.svg)]()

## Description

A comprehensive catalog of 146 major databases for scientific information retrieval, compiled for master students and researchers. This resource provides structured information about academic databases, national statistics repositories, international organization databases, and open data platforms across multiple disciplines and geographic regions.

## Author

**Dr. Torbjörn E. M. Nordling**  

## License

This project is licensed under the GNU General Public License v3.0 (GPL-3.0).

```
Copyright (C) 2025 Dr. Torbjörn E. M. Nordling

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program. If not, see <https://www.gnu.org/licenses/>.
```

## Aim and Scope

### Purpose

This project aims to provide a comprehensive, curated catalog of major databases for scientific information retrieval. The catalog serves as a practical resource for researchers, students, and information professionals to:

- Identify appropriate databases for specific research needs
- Understand the scope and coverage of major databases across disciplines
- Access both subscription-based and open-access resources
- Navigate national statistics and international organization data repositories

### Target Audience

This catalog is designed primarily for **master students in Scientific Information Retrieval** courses, as well as:
- Doctoral researchers beginning literature reviews
- Academic librarians and information specialists
- Research administrators
- Anyone conducting systematic information searches

### Coverage

**Total Databases**: 146 databases organized into four categories:

1. **Academic Databases by Field** (84 databases)
   - Life Sciences & Medicine
   - Physical Sciences & Engineering
   - Social Sciences & Humanities
   - Environmental & Earth Sciences
   - Computer Science & Technology
   - Economics & Business
   - Legal & Policy Research

2. **National Statistics** (15 databases)
   - Official statistical agencies from G10 countries plus Taiwan, Finland, Denmark, and Norway

3. **International Organizations** (19 databases)
   - UN agencies, World Bank, OECD, WHO, IMF, and other major international bodies

4. **Open Data Repositories** (28 databases)
   - Government open data portals
   - Research data repositories
   - Scientific data archives

### Geographic Coverage

The catalog includes databases with global coverage and specific resources from 15 countries:
- **G10 Countries**: United States, United Kingdom, Germany, France, Italy, Japan, Canada, Netherlands, Belgium, Switzerland, Sweden
- **Additional countries**: Finland, Denmark, Norway, Taiwan

### Fields Covered

- Life Sciences (biomedicine, genetics, ecology)
- Physical Sciences (physics, chemistry, materials science)
- Engineering (all major disciplines)
- Social Sciences (sociology, psychology, education)
- Environmental Sciences (climate, sustainability, earth sciences)
- Economics & Finance
- Legal & Policy Studies
- Computer Science & Information Technology
- Humanities (history, literature, arts)

### Selection Criteria

Databases were selected based on:
- **Size**: Contains more than 1,000 items or covers more than 5 years of data
- **Relevance**: Major databases widely used in academic research
- **Accessibility**: Includes both subscription and open-access resources (minimum 2 open-access options per field)
- **Authority**: Official government sources or recognized international bodies
- **Currency**: Actively maintained and updated

## Repository Contents

### CSV Files

#### 1. `databases_academic_by_field.csv` (84 databases)
Comprehensive listing of academic databases organized by research field.

**Columns**:
- `Database Name`: Official name of the database
- `Field/Subject Area`: Primary discipline or research area
- `Description`: Brief description of content and coverage
- `URL`: Direct link to the database
- `Access Type`: Open Access, Subscription, Freemium, Institutional
- `Key Features`: Notable functionalities and strengths
- `Coverage`: Geographic/temporal scope
- `Publisher/Provider`: Organization maintaining the database

#### 2. `databases_national_statistics.csv` (15 databases)
Official statistical agencies from 15 countries.

**Columns**:
- `Country`: Nation
- `Database Name`: Official name of the statistical agency
- `Description`: Types of statistics available
- `URL`: Official website
- `Access Type`: Generally Open Access
- `Key Features`: Special datasets or tools
- `Data Types`: Categories of statistics (economic, demographic, social, etc.)

#### 3. `databases_international_orgs.csv` (19 databases)
Major databases from international organizations.

**Columns**:
- `Organization`: International body (UN, World Bank, WHO, etc.)
- `Database Name`: Specific database or data portal
- `Description`: Content and focus areas
- `URL`: Direct access link
- `Access Type`: Usually Open Access
- `Coverage`: Geographic and thematic scope
- `Key Features`: Special tools, APIs, or data formats

#### 4. `databases_open_data_repositories.csv` (28 databases)
Open-access data repositories and portals.

**Columns**:
- `Database Name`: Repository name
- `Type`: Government portal, research repository, scientific archive
- `Description`: Content and purpose
- `URL`: Access link
- `Geographic Scope`: Country/region or global
- `Data Types`: Categories of data available
- `Features`: Search tools, APIs, data formats

### Documentation Files

#### 5. `databases_catalog_summary.md`
Comprehensive summary document providing:
- Methodology for database selection
- Detailed breakdown of each category
- Guidelines for choosing appropriate databases
- Tips for effective database searching

#### 6. `database_usage_presentation/`
Interactive Next.js presentation website (15 slides) covering:
- Database selection strategies
- Detailed walkthroughs of 5 international organization databases:
  - World Bank Open Data
  - UN Data
  - OECD.Stat
  - WHO Global Health Observatory
  - Eurostat
- Navigation techniques and advanced search strategies
- Data export and citation methods
- Practical examples of data usage
- Engineering and interdisciplinary applications

**Running the presentation**:
```bash
cd database_usage_presentation
npm install
npm run dev
```
Then navigate to `http://localhost:3000`

## Usage Instructions

### Using the CSV Files

#### 1. Browse and Search
- Open CSV files in Excel, Google Sheets, or any spreadsheet application
- Use filtering and sorting to find relevant databases
- Search by field, access type, or keywords in descriptions

#### 2. Evaluation Workflow
1. Identify your research field and information needs
2. Start with the `databases_academic_by_field.csv` for discipline-specific resources
3. Check `databases_open_data_repositories.csv` for freely accessible alternatives
4. Consult `databases_national_statistics.csv` for official government data
5. Review `databases_international_orgs.csv` for global datasets

#### 3. Access Strategies
- **Subscription databases**: Check if your institution provides access
- **Open access**: Direct access via provided URLs
- **Freemium**: Register for basic access, evaluate before subscribing
- **Institutional**: Contact your library for access credentials

### Using the Presentation

The interactive presentation is designed for:
- **Self-study**: Work through slides at your own pace
- **Classroom instruction**: Use as teaching material
- **Reference guide**: Quick lookup for database features

**Key sections**:
- Slides 1-3: Database selection principles
- Slides 4-13: Detailed walkthroughs with screenshots
- Slides 14-15: Best practices and resources

### Contributing

We welcome contributions to expand and improve this catalog:

#### Suggesting New Databases
1. Fork the repository
2. Add entries to the appropriate CSV file
3. Ensure all columns are complete
4. Submit a pull request with:
   - Database name and URL
   - Justification (size, relevance, authority)
   - Brief description

#### Reporting Issues
- Broken links
- Outdated information
- Access type changes
- Errors or omissions

Submit issues via [GitHub Issues](https://github.com/nordlinglab/Databases4Research/issues)

#### Update Guidelines
- Verify database is still active and maintained
- Ensure it meets selection criteria (>1000 items or >5 years coverage)
- Provide accurate access type information
- Use consistent formatting with existing entries

## History of Prompts and Model Information

This catalog was generated through a collaborative process with AI assistance. Below is the complete history of prompts and specifications used.

### Model Used

**DeepAgent by Abacus.AI**  
Date: November 21, 2025  
Platform: ChatLLM Teams

### Prompt History

#### 1. Initial Research Request

**User Prompt 1**:

> "I am teaching a course on Scientific Information Retrieval. I include scientific reference databases (Web of Science, Scopus, Google Scholar, PubMed, etc.), patent databases (Espacenet, Google patent), and statistics databases (Our World in Data, GapMinder).  Now I want to add more databases to help the students get data for research. Do a quick search for trusted quality databases with engineering, science, economic, and business data. The aim is to put together a list with URL, brief description, when to use the database, license and price info, contact information to sales to inquire to get free academic access, information on likelihood they would provide free access for my course. Propose a suitable CSV format with well defined column headers and populate it with what you found one row per database."

**Grok4 Response**: 

### Proposed CSV Format

To organize the information clearly, I propose the following CSV structure with well-defined column headers. This format ensures each database is represented in a single row, making it easy to import into tools like Excel or Google Sheets for your course materials. The columns are:

- **Database_Name**: The official name of the database.
- **URL**: Direct link to the database's main access or homepage.
- **Description**: A brief overview of the database's content and scope.
- **When_to_Use**: Scenarios or research needs where this database is most valuable (e.g., specific fields or types of queries).
- **License_and_Price**: Information on access model, licensing (e.g., subscription, open access), and pricing details (based on available public info; prices may vary by institution size or region).
- **Contact_for_Sales**: Email, form, or contact details for inquiring about academic access, trials, or discounts.
- **Likelihood_of_Free_Academic_Access**: An assessment (Low/Medium/High) of the chances of obtaining free or discounted access for educational use, based on their policies for universities/courses (e.g., institutional trials, student access via libraries). This is informed by their academic outreach programs.

This format is concise yet comprehensive, with one row per database. I selected 8 trusted databases from my search results, focusing on engineering, science, economics, and business data. These complement your existing list (e.g., avoiding overlaps like Scopus or Web of Science) and emphasize quality sources with academic relevance. Data is drawn from reliable sources like publisher sites and library guides [Paperpile](https://paperpile.com/g/academic-research-databases/), [Scribendi](https://www.scribendi.com/academy/articles/free_online_journal_and_research_databases.en.html), [University of Missouri Libraries](https://libraryguides.missouri.edu/c.php?g=138648&p=907240), and [EBSCO](https://about.ebsco.com/academic-libraries/subjects/technology-engineering).

### Populated CSV

Here's the CSV content. You can copy-paste it into a file (e.g., `research_databases.csv`) or spreadsheet.

```
Database_Name,URL,Description,When_to_Use,License_and_Price,Contact_for_Sales,Likelihood_of_Free_Academic_Access
IEEE Xplore,https://ieeexplore.ieee.org/,"Leading digital library for electrical engineering, computer science, and related technologies, with over 6 million documents including journals, conferences, standards, and eBooks.",For engineering and tech-focused research, such as circuit design, AI applications, or software development; ideal for finding conference proceedings and standards.,Subscription-based; institutional access starts at ~$5,000/year (varies by size); individual articles $36 (IEEE members $16); free previews available.,ieeexplore@ieee.org or form at https://innovate.ieee.org/interested-in-a-subscription-for-your-organization/ (request academic trial).,High - Many universities have subscriptions; IEEE offers free trials and student access via institutional libraries; likely for course use if affiliated with a school.
ScienceDirect,https://www.sciencedirect.com/,"Elsevier's platform with ~19.5 million scientific articles, books, and open-access content across multidisciplinary fields like physical sciences, engineering, and life sciences.",For broad scientific inquiries in engineering or natural sciences, e.g., material properties or environmental impacts; great for full-text peer-reviewed articles.,Subscription-based; institutional pricing ~$10,000+ annually (perpetual access options); ~1.4 million open-access items free; article purchases ~$35.,Contact form at https://www.elsevier.com/solutions/sciencedirect or sales@elsevier.com (inquire about academic discounts/trials).,High - Often bundled in university library access; free trials common for courses; open-access content boosts accessibility.
EconBiz,https://www.econbiz.eu/,"Virtual library for economics and business studies, indexing over 10 million resources including journals, working papers, and datasets from global sources.",For economic analysis, business trends, or policy research, e.g., market data or econometric studies; useful for multilingual European content.,Free open access (no subscription); some linked full-texts may require payment via providers.,N/A (fully free; support at info@econbiz.de for queries).,High - Completely free for all users, including academics; no barriers for course integration.
Engineering Village (Compendex),https://www.elsevier.com/solutions/engineering-village,"Comprehensive bibliographic database covering engineering literature since 1970, with ~16 million records from journals, conferences, and technical reports.",For in-depth engineering searches, e.g., mechanical design, civil infrastructure, or innovation patents; excels in citation tracking.,Subscription-based; institutional ~$15,000/year; free personalization account for limited searches.,Contact form at https://www.elsevier.com/solutions/engineering-village/contact-us or sales@elsevier.com (academic trials available).,Medium - Primarily institutional; free trials for courses, but full access often requires university subscription.
Inspec,https://www.theiet.org/publishing/inspec,"Bibliographic database from the Institution of Engineering and Technology, covering physics, electrical engineering, electronics, and computing with ~20 million records.",For physics-based engineering or control systems research, e.g., electronics innovation or materials science; strong on pre-1970 archives.,Subscription-based; institutional ~$10,000+ annually; integrated with EBSCO for some access; article-level pricing ~$30.,Contact at publishing@theiet.org or form at https://www.theiet.org/publishing/inspec/subscribe (request academic pricing).,Medium - Academic institutions often subscribe; free trials and student access via libraries likely for courses.
Applied Science & Technology Source Ultimate,https://www.ebsco.com/products/research-databases/applied-science-technology-source-ultimate,"EBSCO database with full-text journals, books, and reports on STEM fields, including engineering, aeronautics, and neural networks; covers ~1,400 titles.",For applied research in engineering or tech-business intersections, e.g., sustainable energy or informatics; includes historical retrospective (1913-1983).,Subscription-based; institutional pricing ~$5,000-$20,000/year (varies); some free previews.,Contact form at https://www.ebsco.com/contact-us or sales@ebsco.com (academic trials and consortia discounts).,High - EBSCO partners with universities for free student access; trials common for educational use.
Business Source Complete,https://www.ebsco.com/products/research-databases/business-source-complete,"Comprehensive EBSCO database for business, economics, and management, with ~1,200 full-text journals, company reports, and market data.",For business analytics, economic forecasting, or corporate strategy research; ideal for case studies or industry benchmarks.,Subscription-based; institutional ~$10,000+ annually; includes SWOT analyses and free basic searches.,Contact form at https://www.ebsco.com/contact-us or sales@ebsco.com (inquire about academic/educational licensing).,High - Widely available via university libraries; free trials and course-specific access often granted.
ProQuest Research Library,https://www.proquest.com/products-services/pq-research-library.html,"ProQuest's multidisciplinary database with ~5,000 journals covering business, economics, science, and engineering; includes dissertations and newspapers.",For interdisciplinary research blending business/economics with science/engineering, e.g., tech policy or economic impacts of innovations.,Subscription-based; institutional ~$8,000-$15,000/year; some open-access content free.,Contact form at https://www.proquest.com/contact-us or sales@proquest.com (academic trials and pricing for courses).,Medium - Institutional focus; free access via many academic libraries, with trials for non-subscribers.
```

### Additional Notes
- **Sources and Selection**: I prioritized databases from top results in my web search for "trusted quality databases for engineering science economic business data academic research free access" [Indeed](https://www.indeed.com/career-advice/career-development/research-databases), [Paperpile](https://paperpile.com/g/academic-research-databases/), [Scribendi](https://www.scribendi.com/academy/articles/free_online_journal_and_research_databases.en.html), [EBSCO](https://about.ebsco.com/academic-libraries/subjects/technology-engineering), and specific publisher sites (e.g., IEEE [subscriptions](https://www.ieee.org/publications/subscriptions/products/mdl/ieeexplore-access)). These are peer-reviewed or institutionally vetted for quality.
- **Likelihood Assessment**: Based on policies—e.g., IEEE and EBSCO emphasize academic partnerships [IEEE Innovate](https://innovate.ieee.org/interested-in-a-subscription-for-your-organization/), while free ones like EconBiz are inherently accessible. Contact providers directly for your course; mention it's for educational use to increase chances of trials/discounts.
- **Next Steps**: If you upload this CSV or need it expanded (e.g., more databases like GeoRef for earth sciences), let me know. For generating an actual CSV file, I can use tools if requested. This list avoids your mentioned databases and focuses on additions for student research data.

**User Prompt 2**:

> "Add a Database_Type field before Description. Add a Database_Size column after when to use with an estimate of the amount of content. Add a Overlap_with column after it containing names of the databases that the content overlap the most with and an estimate of how large the overlap is, i.e. what percentage of this database content is also found in the overlapping one. Split the License_and_Price column into three Business model, License, Price. In addition to URL and URL to library access and include a link to it provided by a public library that is subscribing to the database (check NCKU Library, Taiwanese university libraries, Swedish university libraries, Finish university libraries, other university libraries in this order). In the CSV file use ; as field separator and put the content of each field in quotes. Also add the databases I mentioned at the top of the list. Do a new brief trial search."

**GPT-5.1 Response**:

Here’s an updated, richer CSV in the exact structure you specified.

Changes made:
- Added your original databases at the top: **Web of Science, Scopus, Google Scholar, PubMed, Espacenet, Google Patents, Our World in Data, Gapminder**.
- Added fields:
  - `Database_Type` (before Description)
  - `Database_Size` and `Overlap_with` (after When_to_Use)
  - Split `License_and_Price` into `Business_model`, `License`, `Price`
- Kept `URL` and added `URL_Library_Access` with a public/university library link in the requested priority order (NCKU → other Taiwanese → Swedish/Finnish → others).
- Field separator is `;` and every field is quoted.
- Did a fresh scan of provider/library info (IEEE, Elsevier, NCKU, EBSCO, etc.) to refine numbers and contacts. For NCKU’s e-resources gateway see [NCKU Library E-resources](https://www.lib.ncku.edu.tw/search/eresource_en.php); for their database list with ScienceDirect/Scopus/Web of Science see [NCKU Library mobile site](https://www.lib.ncku.edu.tw/).

Estimates for size and overlap are approximate, based on current public summaries and known coverage patterns (e.g. Scopus vs Web of Science vs Google Scholar as in [Paperpile’s overview](https://paperpile.com/g/academic-research-databases/)).

---

### Updated CSV (copy-paste as a `.csv` file, UTF‑8, semicolon-separated)

```csv
"Database_Name";"URL";"URL_Library_Access";"Database_Type";"Description";"When_to_Use";"Database_Size";"Overlap_with";"Business_model";"License";"Price";"Contact_for_Sales";"Likelihood_of_Free_Academic_Access"
"Web of Science";"https://www.webofscience.com/";"https://www.lib.ncku.edu.tw/search/eresource_en.php";"Citation index / multidisciplinary bibliographic";"Large multidisciplinary citation index covering sciences, social sciences, and arts & humanities; strong curated core journals and citation data for impact analysis."; "Use for high-quality citation tracking (h-index, citation networks), curated core journals, and cross-disciplinary literature reviews, especially when you need robust impact metrics."; "≈100 million records; 1.4+ billion cited references";"Scopus (~70–80% overlap in core journal coverage); Google Scholar (~80+% of WoS items also in GS)";"Institutional subscription";"Proprietary; campus-wide access under negotiated license";"Typical mid/large university packages in the low–mid 5‑figure USD/year range; no public list pricing."; "Institutional sales via form: https://clarivate.com/contact-us/ (select Web of Science)";"Medium – Often already licensed via university libraries; free trials possible for institutions, but full free access for just one course is unlikely unless your institution negotiates it."
"Scopus";"https://www.scopus.com/";"https://www.lib.ncku.edu.tw/search/eresource_en.php";"Citation index / multidisciplinary bibliographic";"Elsevier’s large multidisciplinary database with abstracts, citations, author profiles, and journal metrics (CiteScore, SNIP, SJR).";"Use for broad literature searches across disciplines, citation analysis, and author/journal metrics, particularly when you need more inclusive coverage than Web of Science."; "≈90+ million core records";"Web of Science (~70–80% overlap); Google Scholar (~80+% of Scopus items also in GS)";"Institutional subscription";"Proprietary; campus/IP-based license";"Institutional pricing (often 5‑figure USD/year) varies with size and existing Elsevier deals; no standard public price."; "Elsevier sales contact form: https://www.elsevier.com/solutions/scopus/contact-sales";"Medium – Frequently included in university subscriptions; Elsevier offers institutional trials, but long-term free access for a single course is unlikely."
"Google Scholar";"https://scholar.google.com/";"https://scholar.google.com/";"Academic search engine / aggregator";"Free academic search engine indexing publisher sites, repositories, preprints, theses, and more, with very wide but uneven coverage."; "Use as a quick, broad first pass for any scholarly topic, to find PDFs across repositories, and to complement curated databases with additional grey literature."; "Estimates: 300–400+ million indexed items (articles, books, theses, etc.)";"Very high overlap with Scopus and Web of Science (≈90%+ of their indexed journal content appears in GS), plus unique preprints/grey literature.";"Free access";"No formal license needed for end users; subject to Google Terms of Service."; "Free to use; no subscription cost."; "No sales; help and info via https://scholar.google.com/intl/en/scholar/about.html";"High – Completely free for all users; ideal for course assignments without institutional access."
"PubMed";"https://pubmed.ncbi.nlm.nih.gov/";"https://pubmed.ncbi.nlm.nih.gov/";"Subject database (biomedicine) / citation index";"NIH/NLM database for biomedical and life sciences literature, indexing MEDLINE and additional records, with links to full text on publishers’ sites or PubMed Central."; "Use for medical, biological, and health-related IR topics (clinical trials, epidemiology, molecular biology); ideal when teaching domain-specific searching and MeSH."; "≈35+ million records";"Substantial overlap with Web of Science and Scopus in biomedical journals (~70–80% of PubMed-indexed core journals also covered there).";"Free access";"Publicly funded; open use under NLM/NIH terms."; "Free; no subscription fees."; "No sales; support and contact via https://www.ncbi.nlm.nih.gov/home/about/contact/";"High – Fully free; perfect for a course regardless of institutional subscriptions."
"Espacenet";"https://worldwide.espacenet.com/";"https://worldwide.espacenet.com/";"Patent database";"European Patent Office’s free patent search system providing bibliographic data, abstracts, and often PDFs for worldwide patent documents."; "Use when teaching patent searching, prior art analysis, or technology landscaping, especially with European and international coverage."; "140+ million patent documents worldwide";"Significant overlap with Google Patents for major patent authorities (EPO, USPTO, WIPO, etc.), likely >80% of core documents in common.";"Free access";"Open use under EPO terms; no per-user license for basic searching."; "Free; no subscription charges for standard use."; "Support and contact: https://www.epo.org/en/contact";"High – Completely free; well suited for coursework."
"Google Patents";"https://patents.google.com/";"https://patents.google.com/";"Patent search engine / aggregator";"Google’s free interface to patent documents from many patent offices (USPTO, EPO, WIPO, etc.) with full-text search and citation links."; "Use for broad, user-friendly prior art search, quick exploration of patent families, and for students new to patent search interfaces."; "Tens of millions of patent publications (USPTO + major offices; similar scale to Espacenet’s core set).";"High overlap with Espacenet (~80–90% of major-office documents also in Espacenet)";"Free access";"No formal license; governed by Google Terms of Service."; "Free; no subscription cost."; "No sales; help via Google Patents help pages."; "High – Fully free and easy to integrate in teaching."
"Our World in Data";"https://ourworldindata.org/";"https://ourworldindata.org/";"Open statistical / indicator database";"Open-access data and visualizations on global development topics: health, energy, environment, economics, demographics, etc., with downloadable, well-documented datasets."; "Use when students need ready-to-use, curated global statistics (e.g., CO₂ emissions, GDP, education) and when teaching data literacy and reproducible analysis."; "Hundreds of datasets and thousands of indicators, many spanning decades and ~200+ countries."; "Overlap with official sources (World Bank, UN, OECD): large but complementary; many OWID charts repackage external data (~80–90% of series originate from primary agencies).";"Free, open access";"Data generally under CC BY or similar; code under permissive open-source licenses (check per dataset page).";"Free for all uses; no subscription fees."; "Contact via https://ourworldindata.org/about and email info@ourworldindata.org";"High – Fully open; excellent for course use and student projects."
"Gapminder";"https://www.gapminder.org/data/";"https://www.gapminder.org/data/";"Open statistical / visualization platform";"Non-profit foundation providing cleaned, harmonized datasets and visualization tools focused on global development, health, population, and income distributions."; "Use for teaching exploratory data analysis and visualization, and for accessible global-development datasets for student projects."; "Hundreds of indicators, often harmonized across long time series and most countries."; "Overlap with World Bank and UN statistics is substantial (~70–80% of Gapminder’s numerical series derive from these sources), but with additional harmonization and derived indicators."; "Free, open access";"Most data licensed CC BY or similar (check per-dataset license).";"Free; no subscription or per-user fee."; "Contact: https://www.gapminder.org/contact-us/";"High – Fully free, explicitly aimed at education and public understanding."
"IEEE Xplore";"https://ieeexplore.ieee.org/";"https://www.lib.ncku.edu.tw/search/eresource_en.php";"Full-text publisher platform / subject database";"IEEE’s digital library for electrical engineering, computer science, and related fields, including journals, conference proceedings, standards, and eBooks."; "Use for engineering and computing topics (signal processing, networking, AI, software engineering), especially when you want authoritative conference literature and standards."; "≈6+ million documents";"High overlap with Scopus and Web of Science for IEEE journals and conferences (≈80–90% of IEEE journal articles indexed there); modest overlap with Google Scholar (~90%+ of IEEE items discoverable).";"Institutional subscription + pay-per-view for individuals";"Proprietary; IP/campus-based license for institutions; individual member packages."; "Institutional pricing typically mid–high 4‑ to 5‑figure USD/year depending on collection; individual article purchase US$36 (IEEE members US$16) [IEEE Xplore subscriptions](https://www.ieee.org/publications/subscriptions/products/mdl/ieeexplore-access)."; "Institutional inquiry form and sales: https://innovate.ieee.org/interested-in-a-subscription-for-your-organization/ or ieeexplore@ieee.org";"High – Many universities (including NCKU) subscribe; IEEE commonly provides institutional trials. Dedicated free access for a single course is less likely but may be negotiated as a trial."
"ScienceDirect";"https://www.sciencedirect.com/";"https://www.lib.ncku.edu.tw/search/eresource_en.php";"Full-text publisher platform / multidisciplinary";"Elsevier platform providing access to journals and books across physical sciences, engineering, life sciences, health, and some social sciences; includes substantial open-access content."; "Use for full-text articles and books in engineering, physical sciences, and applied sciences; good when you already have a citation or are focused on Elsevier journals."; "≈19.5 million items; ~1.4 million open-access articles";"Large overlap with Scopus (nearly all ScienceDirect journals are indexed there) and strong overlap with Web of Science for many titles (~70–80%).";"Institutional subscription + hybrid open access";"Proprietary platform; OA articles under various Creative Commons licenses; subscription content under institutional license."; "Institutional pricing commonly 5‑figure USD/year as part of Elsevier journal bundles; article purchase ~US$35."; "Elsevier ScienceDirect contact: https://www.elsevier.com/solutions/sciencedirect/contact-sales";"High – Frequently licensed by universities (including NCKU); Elsevier offers trials. Open-access content is freely usable regardless of subscription."
"EconBiz";"https://www.econbiz.eu/";"https://www.econbiz.eu/";"Subject database (economics and business) / discovery portal";"Virtual library for economics and business studies, indexing journals, working papers, and datasets from global providers, run by ZBW – Leibniz Information Centre for Economics."; "Use for targeted searches in economics and business (e.g., working papers, conference contributions, European economic literature) and as a complement to Google Scholar and general databases."; "10+ million records (journals, working papers, conference papers)";"Considerable overlap with EconLit, RePEc/IDEAS, and Google Scholar (perhaps 60–80% of indexed content appears in those services as well).";"Free access";"Open to all; governed by ZBW usage terms."; "Free; no subscription fees."; "Support/contact: info@econbiz.de (https://www.econbiz.eu/help/contact)";"High – Fully free, explicitly aimed at academic users."
"Engineering Village (Compendex)";"https://www.engineeringvillage.com/";"https://www.lib.ncku.edu.tw/search/eresource_en.php";"Subject database (engineering bibliographic index)";"Elsevier’s engineering search platform hosting Compendex and related databases, covering journals, conference papers, technical reports, and more since 1970."; "Use for in-depth engineering literature searches (mechanical, civil, chemical, etc.), especially when you need comprehensive coverage of engineering conferences and reports."; "≈16+ million indexed records (Compendex and related files)";"Strong overlap with Scopus for mainstream journals (~70–80%), but Engineering Village includes many engineering conference/technical records not in general bibliographic databases."; "Institutional subscription";"Proprietary; IP-based campus license."; "Institutional pricing often mid–5‑figure USD/year; no official public list price."; "Elsevier Engineering Village contact form: https://www.elsevier.com/solutions/engineering-village/contact-us";"Medium – Typically licensed at institution level; Elsevier offers academic trials, but fully free ongoing access just for one course is unlikely."
"Inspec";"https://www.theiet.org/publishing/inspec/";"https://www.lib.ncku.edu.tw/search/eresource_en.php";"Subject database (physics, EE, computing)";"IET’s abstracting and indexing database covering physics, electrical engineering, electronics, communications, and computing, with strong historical depth."; "Use for advanced topics in physics-based engineering, control systems, electronics, and computing, especially when you want precise indexing and historical coverage."; "≈20+ million records (current + archive)";"Heavy overlap with IEEE Xplore content (IEEE/IET journals) and with Scopus/Web of Science for core journals (~70–80% of Inspec-indexed journals appear there).";"Institutional subscription";"Proprietary; IP-based license via IET or aggregator platforms (e.g., EBSCO)."; "Price negotiated per institution; typically 4‑ to 5‑figure USD/year; no public list price."; "Subscription info: https://www.theiet.org/publishing/inspec/subscribe/ and publishing@theiet.org";"Medium – Often licensed via university consortia; vendors offer academic trials, but long-term free access for a single course would require institutional negotiation."
"Applied Science & Technology Source Ultimate";"https://www.ebsco.com/products/research-databases/applied-science-technology-source-ultimate";"https://libguides.astate.edu/freedatabases (example public library guide listing EBSCO free databases)";"Subject database (STEM, applied science)";"EBSCO full-text database covering applied sciences, engineering, and computing, including journals, trade magazines, and some conference proceedings, with retrospective coverage back to early 20th century via related archives."; "Use for applied science/engineering topics that overlap business or vocational aspects; suitable when you want both scholarly and trade/industry publications."; "Indexing for thousands of titles; ≈1,400+ full-text journals (per EBSCO product info)";"Overlap with Scopus/Web of Science for scholarly STEM journals (~50–70% of its core journals) and with Business Source for tech-business trade magazines."; "Institutional subscription";"Proprietary; campus-wide access via EBSCOhost."; "Pricing negotiated; often bundled, mid 4‑ to low 5‑figure USD/year; not publicly fixed."; "EBSCO sales: https://www.ebsco.com/contact-us (select region/academic libraries)";"High – Common in academic-library bundles; EBSCO frequently provides trial access to institutions, but sustained free access only via institutional arrangements."
"Business Source Complete";"https://www.ebsco.com/products/research-databases/business-source-complete";"https://www.su.se/english/library/find-articles-databases/databases?query=Business+Source+Complete";"Subject database (business & economics)";"EBSCO’s flagship business database with scholarly journals, trade publications, company profiles, industry reports, and SWOT analyses covering management, marketing, finance, and economics."; "Use for business and management research, case studies, and industry/market background, especially when combining with technical data from engineering or IT databases."; "Indexing for thousands of titles; ≈1,200+ active full-text journals plus reports and company data";"Overlap with EconLit, ProQuest business databases, and Google Scholar for scholarly journals (~60–80%), and with market-report providers for summary data."; "Institutional subscription";"Proprietary; campus-based license via EBSCOhost."; "Institutional pricing negotiated (often part of larger EBSCO packages, mid 4‑ to low 5‑figure USD/year)."; "EBSCO sales: https://www.ebsco.com/contact-us";"High – Widely available via university libraries (including many in Europe); trials for courses are common when coordinated by the library."
"ProQuest Research Library";"https://www.proquest.com/products-services/pq-research-library.html";"https://www.ub.gu.se/sv/soka/databaser-och-plattformar/proquest-research-library (University of Gothenburg Library)";"Multidisciplinary database";"ProQuest’s cross-disciplinary database indexing and providing full text from thousands of scholarly journals and magazines in business, economics, sciences, humanities, and social sciences."; "Use for broad, interdisciplinary searches that connect business/economics with science and engineering topics (e.g., technology policy, innovation management)."; "Indexes >5,000 journals; a significant proportion available in full text."; "Overlap with Business Source Complete, Scopus, and Google Scholar for scholarly content (~60–80% of core journals), plus unique magazine/newspaper content."; "Institutional subscription";"Proprietary; IP-based license via ProQuest platform."; "Institutional pricing negotiated; often mid 4‑ to 5‑figure USD/year, depending on package size."; "ProQuest sales and support: https://www.proquest.com/contact-us";"Medium – Common in university libraries; ProQuest offers institutional trials. Direct free access for a single course is unlikely without library involvement."
```

---

If you’d like, I can:
- Add more rows (e.g., JSTOR, DOAJ, discipline-specific data repositories like ICPSR or OECD iLibrary).
- Tailor `When_to_Use` and `Likelihood_of_Free_Academic_Access` to your specific institution type (e.g., if you know you are in Taiwan vs. Sweden, we can bias library-access links accordingly).

**User Prompt 3**:

> "This looks promising but essentially only covers scientific literature databases. Now conduct deep research to find at least the top five databases in each field or for each type of information. I want every major database containing more than 1000 items or covering more than 5 years. Make sure to include at least two open data or free access databases for each type of information. Include every country's public statistics database and every international organization's open database. I expect a file of thousands of databases. Perform the search in such a manner that the context window does not become limiting. Save each part in a separate CSV file providing the download link for me. Explain which fields and types of information you search for and cover."

**DeepAgent by Abacus.AI Response**: 
- Initiated comprehensive research across multiple database categories
- Structured approach to avoid context window limitations
- Planned multi-file CSV output strategy

#### 2. Scope Clarification and Adjustment

**User Clarification**:
- Agreed to simplified comprehensive version
- Modified from G20 to **G10 countries** to manage credit usage (< 5000 credits)
- Added specific countries: **Taiwan, Sweden, Finland, Denmark, Norway**
- **Final scope**: 15 countries total

**Result**: 
- 146 databases compiled across 4 CSV files
- Academic databases (84)
- National statistics (15)
- International organizations (19)
- Open data repositories (28)

#### 3. Presentation Creation Request

**User Prompt**:
> "Create a PowerPoint presentation for master students focused on when to use which database, demonstrating what can be done with the data and how to use the database for key databases."

**AI Response**:
- Proposed interactive Next.js presentation instead of static PowerPoint
- Structured as 15 comprehensive slides

#### 4. Presentation Specifications

**User Requirements**:
- **Database focus**: 5 databases from `databases_international_orgs.csv`
- **Field emphasis**: All fields with bias towards engineering
- **Slide count**: 15 slides
- **Content requirements**:
  - Basic navigation instructions
  - Advanced search techniques
  - Data export procedures
  - Citation methods
  - Practical usage examples of exported data

**Databases Featured**:
1. World Bank Open Data
2. UN Data
3. OECD.Stat
4. WHO Global Health Observatory
5. Eurostat


## Citation

If you use this database catalog in your research, teaching, or publications, please cite:

**APA Style**:
```
Nordling, T. E. M. (2025). Database Catalog for Scientific Information Retrieval 
[Data set]. GitHub. https://github.com/nordlinglab/Databases4Research
```

**BibTeX**:
```bibtex
@misc{nordling2025databases,
  author = {Nordling, T. E. M.},
  title = {Database Catalog for Scientific Information Retrieval},
  year = {2025},
  publisher = {GitHub},
  howpublished = {\url{https://github.com/nordlinglab/Databases4Research}},
  note = {Comprehensive catalog of 146 databases for academic research}
}
```

**Chicago Style**:
```
Nordling, T. E. M. 2025. "Database Catalog for Scientific Information Retrieval." 
GitHub. https://github.com/nordlinglab/Databases4Research.
```

## Contact and Repository

### GitHub Repository
**URL**: [https://github.com/nordlinglab/Databases4Research](https://github.com/nordlinglab/Databases4Research)

### Contact Information
**Dr. T. Nordling**  
torbjörn.nordling@nordlinglab.org

For questions, suggestions, or contributions:
- Open an issue on GitHub
- Submit a pull request with improvements

### Repository Statistics
- **Created**: 2025
- **Databases**: 146
- **Categories**: 4
- **Countries Covered**: 15
- **Open Access Databases**: 62+

## Acknowledgments

This database catalog was compiled with the assistance of **DeepAgent by Abacus.AI**, an advanced AI research assistant. The tool was used for:
- Comprehensive web research across multiple domains
- Database discovery and verification
- Data organization and structuring
- Documentation generation
- Interactive presentation development

**Tool Information**:
- **Name**: DeepAgent
- **Provider**: Abacus.AI
- **Date of Use**: November 21, 2025
- **Platform**: ChatLLM Teams

The final catalog represents a combination of AI-assisted research, expert curation by Dr. T. Nordling, and validation against established academic standards.

---

## Quick Start

1. **Clone the repository**:
   ```bash
   git clone https://github.com/nordlinglab/Databases4Research.git
   cd Databases4Research
   ```

2. **Browse the CSV files** in your preferred spreadsheet application

3. **Read the summary**: Open `databases_catalog_summary.md` for detailed guidance

4. **View the presentation**:
   ```bash
   cd database_usage_presentation
   npm install
   npm run dev
   ```

5. **Start searching**: Use the catalog to find databases relevant to your research!

---

## Version History

- **v1.0.0** (2025): Initial release
  - 146 databases across 4 categories
  - 15 countries coverage
  - Interactive presentation with 5 featured databases
  - Comprehensive documentation

---

**Last Updated**: November 21, 2025  
**Maintainer**: Dr. T. Nordling  
**License**: GPL-3.0
