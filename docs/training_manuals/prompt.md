docs/training_manuals/DMC_Circuit.md Break this document into sections in separate files. Use subagents to analyse each section and identify process and equipment issues — things that can go wrong that affect circuit performance, separation efficiency, throughput, or product quality. Exclude generic safety, housekeeping, and training items.
 Definition of Recovery (Metallurgical/Ash-based):
 Recovery is not magnetite recovery — it is the organic efficiency of
  separation, calculated from ash values:
 Full formula (use when all three ash values are available):
 R = 100 * (100 - ca) * (fa - ta) / ((100 - fa) * (ca - ta))
 Yield-based formula (use when tailings ash is unavailable):
 R = y * (100 - ca) / (100 - fa)
 Where: ca = concentrate ash %, fa = feed ash %, ta = tailings ash %,
  y = yield (0–100)

Issue format:
- Issue title — description of the process or equipment problem and its effect on recovery, yield, or circuit performance
- Equipment tags: [tag numbers of all equipment involved, e.g. CCY101, CSC102, CPU102]
- Sensor tags: [tag numbers of instruments that could detect or diagnose this issue, e.g. CPU102-DIT01, CSU102-LIT01]




---

docs/training_manuals/DMC_Circuit.md Break    
  this document into sections                   
  in separate files. Use subagents to analyse   
  each section and identify
  process and equipment issues — things that can
   go wrong that affect                       
  circuit performance, separation efficiency,
  throughput, or product                        
  quality. Exclude generic safety, housekeeping,
   and training items.                          
                                              
  Definition of Recovery
  (Metallurgical/Ash-based):
  Recovery is not magnetite recovery — it is the
   organic efficiency of
  separation, calculated from ash values:
  Full formula (use when all three ash values   
  are available):
    R = 100 * (100 - ca) * (fa - ta) / ((100 -  
  fa) * (ca - ta))                            
  Yield-based formula (use when tailings ash is
  unavailable):                                 
    R = y * (100 - ca) / (100 - fa)
  Where: ca = concentrate ash %, fa = feed ash  
  %, ta = tailings ash %,                     
    y = yield (0–100)
                                                
  Issue format:
  - Issue title — description of the process or 
  equipment problem and its                   
    effect on recovery, yield, or circuit
  performance
  - Equipment tags: [tag numbers of all
  equipment involved,
    e.g. CCY101, CSC102, CPU102]
  - Sensor tags: [tag numbers of instruments    
  that could detect or diagnose
    this issue, e.g. CPU102-DIT01, CSU102-LIT01]
                                              
  All output files go into a new folder named   
  after the source file with
  the suffix _issue_analysis (e.g.              
  DMC_Circuit_issue_analysis/), created         
  inside the same directory as the source file.
  Within that folder:                           
  - A sections/ subfolder contains all section
  content files and their                       
    corresponding issues files                
  - The top-level _issue_analysis/ folder       
  contains only the two summary                 
    files
                                                
  Output the following files:                 
  1. sections/DMC_Circuit_01_<section_name>.md —
   content for each section                     
  2. sections/DMC_Circuit_01_<section_name>_issu
  es.md — issues for each                       
     section, in the issue format above       
  3. DMC_Circuit_issues_master.md — consolidates
   all section issues files                     
     in order, with a section heading for each,
  at the top level of the                       
     _issue_analysis folder                   
  4. DMC_Circuit_issues_severity.md — severity  
  and relationships analysis,                 
     at the top level of the _issue_analysis
  folder, referencing                           
     DMC_Circuit_issues_master.md
                                                
  DMC_Circuit_issues_severity.md must contain:  
  - A brief summary of any explicit severity
  signals in the source document                
    (quoted language, quantitative multipliers,
  ordering of limitations)
  - Issues ranked into severity tiers from most
  to least effect on organic                    
    recovery, using the recovery formula as the
  measure. Within each tier,                    
    note whether severity is immediate,       
  sustained, or progressive/silent.
    Reference issue locations by section heading
   in the master file rather
    than repeating descriptions.
  - A table of issues that appear in more than
  one section, with a note on                   
    why they recur (same failure appearing as
  root cause in one section and                 
    consequence in another, etc.)             
  - Parent-child issue maps showing causal
  chains and any self-reinforcing               
    feedback loops identified across sections
  - A short summary of the highest-leverage     
  issues: those where early                   
    intervention has disproportionate effect on
  overall recovery