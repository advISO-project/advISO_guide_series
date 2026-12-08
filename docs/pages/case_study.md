# The Pathogen Exemplar case study

```{raw} html
<div class="gs-cs">
  <img src="../_static/images/exemplar_logo.svg" alt="Pathogen Exemplar: an advISO case study" class="gs-cs-logo">
  <p>A few years ago, a pathogen known as Pathogen Exemplar began causing outbreaks of serious infection across the region. Strains resistant to the first-line treatment soon began to spread, and existing resistance testing took weeks. The regional laboratory was asked to set up <b>Exemplar sequencing</b>, a whole-genome sequencing service that predicts resistance within days and assigns each sample to a lineage.</p>
  <p class="gs-cs-note">Pathogen Exemplar and the Exemplar sequencing service are not real, but the procedures are loosely based on real procedures used within ISO-accredited laboratories.</p>
</div>
```

Every guide in the series uses this one laboratory as its worked example. Because the same teams, steps and documents appear throughout, you can follow a single service from writing its SOPs to assessing the people who carry them out.

## One sample, four teams

A single sample passes through ten steps on its way from the clinician's request to the clinical report, and responsibility for those steps is shared between four teams.

```{raw} html
<div class="gs-teams">
  <div class="gs-team" style="--c:#7A3E9D"><b>Sample reception</b><span>Receives requests and samples, checks them against the acceptance criteria and registers them in LIMS.</span></div>
  <div class="gs-team" style="--c:#2E8A5B"><b>Wet laboratory</b><span>Extracts nucleic acid, prepares sequencing libraries, and runs the sequencer.</span></div>
  <div class="gs-team" style="--c:#1D6492"><b>Bioinformatics</b><span>Receives the sequence data, runs the analysis pipeline, checks results QC and stores the data.</span></div>
  <div class="gs-team" style="--c:#C25A16"><b>Clinical scientists</b><span>Interpret the results, and prepare and authorise the clinical report.</span></div>
</div>
```

```{figure} ../_static/images/exemplar_sample_journey.svg
:width: 100%
:alt: Swimlane diagram of the ten Exemplar sequencing steps across sample reception, the wet laboratory, bioinformatics and clinical scientists

The Exemplar sequencing sample journey. Each step is coloured by the team that owns it, and each change of column is a handoff from one team to another.
```

## Where it appears in each guide

```{raw} html
<div class="gs-where">
  <a class="gs-wh" href="https://adviso-sop-guide.readthedocs.io/" style="--b:#65C27C;--d:#26753E;--t:#EDF9EF"><b>SOP Writing Guide</b><span>Six of the laboratory's SOPs are the worked examples for every building block, from sample receipt to report authorisation, with pipeline code review and staff training as accessory procedures.</span></a>
  <a class="gs-wh" href="https://adviso-competency-guide.readthedocs.io/" style="--b:#F4877F;--d:#9A4541;--t:#FFF1EF"><b>Competency Guide</b><span>The bioinformatics team's training and competency SOP, and one new team member's portfolio, followed from first assessment to authorisation.</span></a>
  <a class="gs-wh" href="https://adviso-glossary.readthedocs.io/" style="--b:#C592EA;--d:#774E94;--t:#F9F2FF"><b>Glossary of Terms</b><span>Every entry has examples from Exemplar sequencing, showing what each term means in the wet laboratory and in bioinformatics.</span></a>
  <a class="gs-wh" href="https://adviso-validation-guide.readthedocs.io/" style="--b:#6EADFE;--d:#3164A3;--t:#EDF6FF"><b>Validation Guide</b><span>Validating the Exemplar sequencing pipeline.</span></a>
  <a class="gs-wh" href="https://adviso-audit-guide.readthedocs.io/" style="--b:#D7A035;--d:#855A00;--t:#FCF4E8"><b>Audit Guide</b><span>Auditing the Exemplar sequencing service.</span></a>
</div>
```
