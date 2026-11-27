# convert_access.py log

| Why | From | To | Times |
|---|---|---|---|
| Author-year natbib commands to IEEE numbered citations | `19 possessive, 73 \citet, 97 \citep` | `Name et al.~\cite{..} / \cite{..}` | 0 |
| IEEE drop-cap opening of the first paragraph | `\section{Introduction}\label{sec:intro}  Organisations` | `\section{Introduction}\label{sec:intro}  \PARstart{O}{rganisations}` | 1 |
| IEEE Access calls these supplementary files, not Online Resources | `Online Resource~1` | `Supplementary File~1` | 9 |
| IEEE Access calls these supplementary files, not Online Resources | `Online Resource~2` | `Supplementary File~2` | 2 |
| IEEE Access has a Data Availability section, not a statement block | `see also the data availability statement` | `see also the Data Availability section` | 1 |
| sn-jnl \botrule is not defined in ieeeaccess; booktabs \bottomrule | `\botrule` | `\bottomrule` | 15 |
| Tables placed for the two-column layout | `5 wide (table*), 9 one column` | `tab:criteria, tab:ftexcl, tab:notret, tab:objectives, tab:strings span both columns` | 0 |
| Traceability longtable (not allowed in two-column mode) set as a page-wide table* | `longtable` | `table*` | 1 |
| figure spans both columns at drawn size; file named per IEEE graphics naming rule | `\begin{figure}[!htbp] \centering \includegraphics{Fig1}` | `\begin{figure*}[!t] \centering \includegraphics{opol1}` | 1 |
| figure spans both columns at drawn size; file named per IEEE graphics naming rule | `\begin{figure}[!htbp] \centering \includegraphics{Fig2}` | `\begin{figure*}[!t] \centering \includegraphics{opol2}` | 1 |
| figure spans both columns at drawn size; file named per IEEE graphics naming rule | `\begin{figure}[!htbp] \centering \includegraphics{Fig3}` | `\begin{figure*}[!t] \centering \includegraphics{opol3}` | 1 |
| DOI repeated as a note for IEEEtran.bst | `doi = {...}` | `note = {doi: ...}` | 44 |
