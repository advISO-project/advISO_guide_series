# The Pathogen Exemplar worked example

```{raw} html
<div class="gs-csx">
  <div class="gs-csx-h"><span class="gs-csx-tag">Worked example</span><span>One laboratory, followed through every guide</span></div>
  <div class="gs-csx-top">
    <img src="../_static/images/exemplar_logo.svg" alt="Pathogen Exemplar: an advISO worked example" class="gs-csx-logo">
    <p class="gs-csx-lead">A fictional pathogen, and the whole-genome sequencing service a regional laboratory sets up to track its drug-resistant strains.</p>
  </div>
  <div class="gs-csx-story">
    <p>A few years ago, a pathogen known as Pathogen Exemplar began causing outbreaks of serious infection across the region. Treatment with Drug A brought the early outbreaks under control, but strains resistant to it soon began to spread, and some lineages were linked to clusters of cases that were hard to treat.</p>
    <p>Existing resistance testing took weeks, which was too slow to guide treatment or to track outbreaks as they unfolded. The regional laboratory was therefore asked to set up <b>Exemplar sequencing</b>, a new whole-genome sequencing service. It predicts resistance within days and assigns each sample to a lineage, so outbreaks can be followed in near real time.</p>
    <p>The laboratory is accredited to <a href="https://www.iso.org/standard/76677.html" target="_blank" rel="noopener">ISO 15189</a>, and the new service is to be brought within its scope of accreditation. The advISO guides follow that work, pillar by pillar.</p>
  </div>
  <dl class="gs-facts">
    <div><dt>The test</dt><dd>Whole-genome sequencing for resistance prediction and lineage assignment</dd></div>
    <div><dt>Platform</dt><dd>Illumina MiSeq i100</dd></div>
    <div><dt>Laboratory</dt><dd>Clinical pathogen genomics, accredited to ISO 15189</dd></div>
    <div><dt>Teams</dt><dd>Sample reception, wet laboratory, bioinformatics, clinical scientists</dd></div>
    <div><dt>Sample journey</dt><dd>Ten steps, from request to report</dd></div>
    <div><dt>In the guides</dt><dd>Worked examples in every guide in the series</dd></div>
  </dl>
  <p class="gs-csx-note"><span class="gs-csx-fic">Fictional</span>Pathogen Exemplar and the Exemplar sequencing service are not real, but the procedures are loosely based on real procedures used within ISO-accredited laboratories.</p>
</div>
```

## The test at a glance

A clinician requests Exemplar sequencing to help decide how to treat a patient. The laboratory sequences the pathogen's genome on the Illumina MiSeq i100 platform, and a bioinformatics pipeline turns the raw reads into a consensus sequence, assigns a lineage and predicts resistance. The results are interpreted, authorised and returned to the requesting clinician as a clinical report.

```{figure} ../_static/images/exemplar_overview.svg
:width: 100%
:alt: The Exemplar sequencing test in five stages - request from the clinician; sample receipt by sample reception; sequencing in the wet laboratory; analysis by bioinformatics; interpretation and reporting by the clinical scientists.

The Exemplar sequencing test in five stages, from the clinician's request to the clinical report.
```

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

Their work is split into ten steps, numbered EX-01 to EX-10. Each change of column in the diagram is a handoff from one team to another, and each handoff is a point where one team relies on another's work.

```{figure} ../_static/images/exemplar_sample_journey.svg
:width: 100%
:alt: Swimlane diagram of the ten Exemplar sequencing steps across sample reception, the wet laboratory, bioinformatics and clinical scientists

The Exemplar sequencing sample journey. Each step is coloured by the team that owns it, and each change of column is a handoff from one team to another.
```

## Where it appears in each guide

Each guide uses the same laboratory to show its pillar in practice.

```{raw} html
<div class="gs-where">
  <a class="gs-wh" href="https://adviso-sop-guide.readthedocs.io/" style="--b:#65C27C;--d:#26753E;--t:#EDF9EF"><b>SOP Writing Guide</b><span>Six of the laboratory's SOPs are the worked examples for every building block, from sample receipt to report authorisation, with pipeline code review and staff training as accessory procedures.</span></a>
  <a class="gs-wh" href="https://adviso-competency-guide.readthedocs.io/" style="--b:#F4877F;--d:#9A4541;--t:#FFF1EF"><b>Competency Guide</b><span>The bioinformatics team's training and competency SOP, and one new team member's portfolio, followed from first assessment to authorisation.</span></a>
  <a class="gs-wh" href="https://adviso-glossary.readthedocs.io/" style="--b:#C592EA;--d:#774E94;--t:#F9F2FF"><b>Glossary of Terms</b><span>Every entry has examples from Exemplar sequencing, showing what each term means in the wet laboratory and in bioinformatics.</span></a>
  <a class="gs-wh" href="https://adviso-validation-guide.readthedocs.io/" style="--b:#6EADFE;--d:#3164A3;--t:#EDF6FF"><b>Validation Guide</b><span>Validating the Exemplar sequencing pipeline.</span></a>
  <a class="gs-wh" href="https://adviso-audit-guide.readthedocs.io/" style="--b:#D7A035;--d:#855A00;--t:#FCF4E8"><b>Audit Guide</b><span>Auditing the Exemplar sequencing service.</span></a>
</div>
```
