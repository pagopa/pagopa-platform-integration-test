"""Static contract regressions and isolated syntax probes, not agent execution."""
import json
import re
from pathlib import Path

import pytest
from behave.parser import parse_feature
from dynaconf.vendor.ruamel.yaml import YAML


ROOT = Path(__file__).resolve().parents[3]
SKILLS = ROOT / '.github' / 'skills'
DOCS = ROOT / 'docs' / 'use-cases'
SKILL_NAMES = ('uc-to-feature', 'uc-scenario-context', 'uc-test-data')
REPORTS = {
    '00-run': ('run', None, []),
    '01-context': ('context', 'uc-scenario-context', []),
    '02-test-data': ('test-data', 'uc-test-data', ['01-context.md']),
    '03-feature-report': (
        'feature-report', 'uc-to-feature', ['01-context.md', '02-test-data.md']
    ),
}
HEADINGS = {
    '00-run': [
        'Agreed inputs', 'Scenario inventory', 'Artifacts', 'Questions', 'History'
    ],
    '01-context': [
        'Sources', 'Functional evidence', 'Mapping', 'Oracles',
        'Data requirements', 'Questions', 'Readiness',
    ],
    '02-test-data': [
        'Sources', 'Data resolution', 'Combinations', 'Decisions',
        'Scenario warnings', 'Optional catalogue', 'Readiness',
    ],
    '03-feature-report': [
        'Feature outputs', 'Mapping', 'Coverage', 'Data and oracles',
        'Questions', 'Checks', 'Engineer handoff', 'Readiness',
    ],
}


def _read(path: Path) -> str:
    """Read a repository document without modifying its contents."""
    return path.read_text(encoding='utf-8-sig')


def _table_rows(text: str, header: str) -> list[list[str]]:
    """Read one named Markdown table, rejecting malformed column counts."""
    lines = text.splitlines()
    start = lines.index(header)
    width = len(re.split(r'(?<!\\)\|', header)) - 2
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith('|'):
            break
        cells = [cell.strip() for cell in re.split(r'(?<!\\)\|', line)[1:-1]]
        assert len(cells) == width, line
        rows.append(cells)
    return rows


@pytest.mark.parametrize('name', SKILL_NAMES)
def test_skill_metadata_and_resume_gate(name: str) -> None:
    """Keep discoverable skill metadata and an explicit continuity gate."""
    text = _read(SKILLS / name / 'SKILL.md')
    assert text.startswith('---\n')
    metadata = text.split('---', 2)[1]
    assert f"name: {name}\n" in metadata
    description = metadata.split('description: >-', 1)[1].strip()
    assert 0 < len(description) <= 1024
    assert 'human continuity' in text
    assert 'ownership rules' in text


@pytest.mark.parametrize('name', REPORTS)
def test_report_schema_and_dependencies_remain_v1(name: str) -> None:
    """Preserve existing report fields, headings and acyclic dependencies."""
    text = _read(DOCS / 'workflow-templates' / f"{name}.template.md")
    metadata = text.split('---', 2)[1]
    assert set(re.findall(r'^([a-z_]+):', metadata, re.MULTILINE)) == {
        'schema', 'artifact', 'producer_skill', 'task_id', 'uc_id', 'run_id',
        'uc_input', 'uc_revision', 'environment', 'revision', 'status',
        'updated_at', 'inputs',
    }
    artifact, producer, dependencies = REPORTS[name]
    assert 'schema: uc-workflow/v1\n' in metadata
    assert f"artifact: {artifact}\n" in metadata
    if producer is not None:
        assert f"producer_skill: {producer}\n" in metadata
    actual_inputs = re.findall(r'^  - path: "\{run-directory\}/([^"]+)"', metadata, re.MULTILINE)
    assert actual_inputs == dependencies
    assert '00-run.md' not in metadata
    assert re.findall(r'^## (.+)$', text, re.MULTILINE) == HEADINGS[name]


def test_report_columns_remain_compatible() -> None:
    """Retain columns needed by existing v1 producers and consumers."""
    expected_headers = {
        '00-run': '| Artifact | Producer skill | Path | Revision | State |',
        '01-context': (
            '| Oracle id | Scenario id | AC or postcondition | Property and expected value '
            '| Timing semantics | Evidence ids | State |'
        ),
        '02-test-data': (
            '| Data id | Scenario id | Parameter and constraints | Value or TODO token '
            '| Source id and passage | Admission | Fitness | Availability evidence '
            '| Unresolved reason |'
        ),
        '03-feature-report': (
            '| UC element | Scenario id | Feature path | Scenario title '
            '| Examples row or not-applicable | Coverage and reason |'
        ),
    }
    for name, header in expected_headers.items():
        text = _read(DOCS / 'workflow-templates' / f"{name}.template.md")
        _table_rows(text, header)


def test_all_local_contract_links_and_tables() -> None:
    """Find broken local links and malformed tables across workflow assets."""
    paths = [
        path for name in SKILL_NAMES for path in (SKILLS / name).glob('*.md')
    ]
    paths.extend((DOCS / 'workflow-templates').glob('*.md'))
    paths.extend([
        DOCS / 'uc-workflow.md', DOCS / 'uc-workflow-validation.md',
        ROOT / 'docs' / 'agent-personas' / 'qa-analyst.md',
        ROOT / 'docs' / 'agent-personas' / 'qa-orchestrator.md',
        ROOT / 'docs' / 'agent-personas' / 'qa-closer.md',
        ROOT / 'docs' / 'agent-personas' / 'qa-engineer.md',
        ROOT / 'docs' / 'agent-personas' / 'qa-runner.md',
        ROOT / 'docs' / 'agent-personas' / 'python-utility-engineer.md',
        ROOT / '.github' / 'agents' / 'QA-runner.agent.md',
        ROOT / '.github' / 'instructions' / 'run-tests.instructions.md',
        ROOT / '.github' / 'agents' / 'QA-engineer.agent.md',
        ROOT / '.github' / 'agents' / 'Python-utility-engineer.agent.md',
        SKILLS / 'review-behave-steps' / 'SKILL.md',
        ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md',
        ROOT / '.github' / 'agents' / 'QA-analyst.agent.md',
        ROOT / '.github' / 'agents' / 'QA-orchestrator.agent.md',
        ROOT / '.github' / 'agents' / 'Qa-closer.agent.md',
        SKILLS / 'review-feature-files' / 'SKILL.md',
        SKILLS / 'ppa-readme' / 'SKILL.md',
        SKILLS / 'ppa-commit' / 'SKILL.md',
        SKILLS / 'ppa-pr' / 'SKILL.md',
        ROOT / '.github' / 'instructions' / 'gherkin.instructions.md',
        ROOT / '.github' / 'instructions' / 'python-scripts.instructions.md',
    ])
    paths.extend((ROOT / 'docs' / 'workflows' / 'qa-analyst').glob('*.md'))
    paths.extend((ROOT / 'docs' / 'workflows' / 'qa-closer').glob('*.md'))
    paths.extend((ROOT / 'docs' / 'workflows' / 'qa-engineer').glob('*.md'))
    paths.extend((ROOT / 'docs' / 'workflows' / 'qa-runner').glob('*.md'))
    paths.extend((ROOT / 'docs' / 'workflows' / 'qa-orchestrator').glob('*.md'))
    paths.extend((ROOT / 'docs' / 'workflows' / 'python-utility-engineer').glob('*.md'))
    paths.extend((ROOT / 'docs' / 'adr').glob('ADR-*.md'))
    for path in paths:
        text = _read(path)
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', text):
            if '://' in target or target.startswith('#'):
                continue
            assert (path.parent / target.split('#', 1)[0]).exists(), (path, target)
        width = None
        for line in text.splitlines():
            if not line.startswith('|'):
                width = None
                continue
            count = len(re.split(r'(?<!\\)\|', line)) - 2
            if width is None:
                width = count
            assert count == width, (path, line)
    assert not (DOCS / 'UC-template.md').exists()
    assert (SKILLS / 'uc-to-feature' / 'UC-template.md').is_file()


def test_registry_permissions_separate_production_and_invalidation() -> None:
    """Protect inventory ownership and forbid taking over other producers."""
    text = _read(DOCS / 'uc-workflow.md')
    rows = _table_rows(text, '| Sezione o operazione | Chi puo aggiornarla | Limite |')
    permissions = {row[0]: row[1:] for row in rows}
    assert len(permissions) == 6
    assert permissions['Scenario inventory'][0] == (
        'uc-to-feature (iniziale); uc-scenario-context'
    )
    assert 'senza registrarli autonomamente' in permissions['Scenario inventory'][1]
    assert permissions['Questions'][0] == 'Tutte e tre le skill'
    assert permissions['Artifacts: produzione'][0] == "Skill proprietaria dell'output"
    assert 'senza cambiare produttore, percorso o revisione' in (
        permissions['Artifacts: invalidazione'][1]
    )
    assert "update only this output's registry row" not in (
        _read(SKILLS / 'uc-scenario-context' / 'SKILL.md')
    )


def test_invalidation_reaches_features_without_registry_cycles() -> None:
    """Keep the documented invalidation graph and administrative no-op."""
    text = _read(DOCS / 'uc-workflow.md')
    rows = _table_rows(text, '| Contenuto cambiato | Output da invalidare nel registro |')
    actual = {row[0]: row[1] for row in rows}
    assert actual == {
        'UC, ambiente o decisione funzionale': 'context, test-data, feature-report, feature',
        '01-context.md': 'test-data, feature-report, feature',
        'Fonte o decisione solo dati': 'test-data, feature-report, feature',
        '02-test-data.md': 'feature-report, feature',
        'Feature registrata modificata manualmente': 'feature interessata, feature-report',
        '03-feature-report.md modificato manualmente': 'feature-report, feature',
        'History o sola conferma di continuita': 'Nessuno',
    }
    assert 'la run passa a `in_progress`' in text
    assert 'not_created` resta tale' in text
    assert 'Non creare cicli di auto-invalidazione' in text


def test_continuity_is_scoped_human_confirmation_not_integrity_proof() -> None:
    """Keep refusal, legacy handling and no automatic freshness guarantees."""
    text = _read(DOCS / 'uc-workflow.md')
    for clause in (
        'non una certificazione automatica di integrita',
        'una risposta generica non copre file non elencati',
        'Q di\nQuestions e in History',
        'bloccare la ripresa',
        'non approva nuovi candidati',
        'non rinnova la\ndisponibilita',
        'non una conversione silenziosa',
        'Non cancellare file o modifiche\nmanuali automaticamente',
    ):
        assert clause in text
    skill = _read(SKILLS / 'uc-to-feature' / 'SKILL.md')
    assert 'Missing confirmation blocks resumption even in assemble-only' in skill
    assert 'not new schema\nfields' in skill


def test_data_ids_describe_requirements_not_each_value() -> None:
    """Guard the requirement namespace while allowing per-case resolutions."""
    text = _read(SKILLS / 'uc-test-data' / 'SKILL.md')
    assert 'never allocate\n  new D ids here' in text
    assert 'A D identifies the requirement, not each selected value' in text
    assert 'Each resolution retains its own' in text
    assert 'Repeating\n  the token does not assert equal concrete values' in text
    assert 'Distinct values get distinct ids' not in text
    context = _read(SKILLS / 'uc-scenario-context' / 'SKILL.md')
    assert 'Only context allocates new D ids' in context
    assert 'explicit relationships' in context


def test_canonical_availability_and_catalogue_states() -> None:
    """Avoid synonyms that violate the fixed report vocabulary."""
    text = _read(SKILLS / 'uc-test-data' / 'SKILL.md')
    for value in (
        'documented-not-checked', 'user-confirmed', 'unknown-to-prepare',
        'not-requested', 'not-saved', 'pending-confirmation',
    ):
        assert f"`{value}`" in text
    for obsolete in (
        '`documented, not checked in environment`', '`confirmed by user`',
        '`unknown/to prepare`', '`not requested`', '`not saved`',
        '`pending confirmation`',
    ):
        assert obsolete not in text


def test_intermediate_checks_use_real_functional_evidence() -> None:
    """Allow required documented responses without manufacturing AC ids."""
    text = _read(SKILLS / 'uc-to-feature' / 'SKILL.md')
    assert 'supported by the UC or admitted documentation, including ACs' in text
    assert 'internal check alone never justifies it' in text
    assert 'Intermediate checks need not have an invented AC' in text
    assert 'only when an AC or a postcondition' not in text
    context = _read(SKILLS / 'uc-scenario-context' / 'SKILL.md')
    assert 'do not invent an AC to fit the template' in context


def test_many_ac_to_one_case_and_flow_alias_examples_are_preserved() -> None:
    """Preserve cardinality and alias examples without inventing a matcher."""
    text = _read(SKILLS / 'uc-to-feature' / 'ac-flow-references.md')
    groups = _table_rows(text, '| Criteria and target | Gherkin grouping |')
    assert groups == [
        ['AC01 and AC02 both reference FP', 'One main-flow scenario/outline checking both'],
        ['AC03 and AC04 both reference AF02', 'One AF02 scenario/outline checking both'],
        ['AC05 and AC06 both reference EF01', 'One negative EF01 scenario/outline checking both'],
    ]
    assert 'not individual ACs' in text
    references = dict(_table_rows(text, '| AC reference fragment | Resolution |'))
    for alias, target in (
        ('`(f . p .)`', 'FP'), ('`(a . f . 02)`', 'AF-02'),
        ('`(E . F . 1)`', 'EF-01'), ('`(AF 99)`', 'Unresolved: target absent'),
    ):
        assert references[alias] == target
    assert references['`non si applica ad AF02`'].startswith('Excludes AF-02')
    assert 'an executable parser' not in text


def test_acceptance_matrix_covers_all_contract_cases_without_claiming_runs() -> None:
    """Keep expected agent checks distinct from observed execution results."""
    text = _read(DOCS / 'uc-workflow-validation.md')
    rows = _table_rows(
        text,
        '| Caso | Preparazione astratta | Risultato atteso '
        '| Evidenza da controllare nella prova agente |',
    )
    assert [row[0] for row in rows] == [f"V-{number:02d}" for number in range(1, 58)]
    assert all(all(cell for cell in row) for row in rows)
    assert "non un motore sostitutivo che simula l'agente" in text
    assert 'non risultati osservati' in text


def test_interpretation_focus_and_scoped_decisions() -> None:
    """Keep the authorized goal and source-policy decisions explicit."""
    persona = ' '.join(
        _read(ROOT / 'docs' / 'agent-personas' / 'qa-analyst.md').split()
    )
    translation = ' '.join(_read(SKILLS / 'uc-to-feature' / 'SKILL.md').split())
    policy = ' '.join(
        _read(SKILLS / 'uc-scenario-context' / 'source-policy.md').split()
    )
    workflow = ' '.join(_read(DOCS / 'uc-workflow.md').split())
    assert 'Prioritize the authorized functional goal, not the volume of source material.' in persona
    assert 'Functional focus and boundaries from the UC and explicit scoped human clarifications.' in translation
    assert 'a scope restriction, a requirement clarification and a decision' in policy
    assert 'does not prove that the property cannot affect product behaviour' in policy
    assert 'automatic precedence' in policy
    assert 'come righe della tabella Agreed inputs, senza nuovi campi o template' in workflow


def test_interpretation_documented_paths_preserve_inventory_ownership() -> None:
    """Keep paths the UC does not cover out of the inventory and the feature."""
    translation = ' '.join(_read(SKILLS / 'uc-to-feature' / 'SKILL.md').split())
    workflow = ' '.join(_read(DOCS / 'uc-workflow.md').split())
    for clause in (
        'distinct documented path',
        'anchor to a UC operation or step',
        'trigger, required sequence and outcome',
        'Do not invent UC flow or AC identifiers',
        'Different paths are not data variants',
        'is not added to the inventory or to the feature',
        'The UC is the main guide',
    ):
        assert clause in translation
    context = ' '.join(_read(SKILLS / 'uc-scenario-context' / 'SKILL.md').split())
    assert 'Never register a path the UC does not cover' in context
    assert "regola d'inventario di uc-to-feature" in workflow
    assert 'ma non li registra come SC' in workflow
    assert 'uc-to-feature (iniziale); uc-scenario-context' in workflow
    assert 'i dati mantengono l\'ownership delle sole C' in workflow


def test_interpretation_ac_checks_preserve_source_defined_criteria() -> None:
    """Require source-defined Then/And checks without losing AC traceability."""
    references = ' '.join(
        _read(SKILLS / 'uc-to-feature' / 'ac-flow-references.md').split()
    )
    translation = ' '.join(_read(SKILLS / 'uc-to-feature' / 'SKILL.md').split())
    assert 'Every AC requires source-supported Then/And verification' in references
    assert 'including checks required before advancing the flow' in references
    assert 'if the criterion is sending a message, verify sending' in references
    assert 'many-to-one grouping' in references
    assert 'Every AC must be satisfied by at least one' in translation
    assert 'Preserve each AC separately in Coverage' in translation


def test_interpretation_postconditions_cover_positive_flows_independently_of_ef_ac() -> None:
    """Keep positive postconditions independent of similar EF criteria."""
    references = ' '.join(
        _read(SKILLS / 'uc-to-feature' / 'ac-flow-references.md').split()
    )
    translation = ' '.join(_read(SKILLS / 'uc-to-feature' / 'SKILL.md').split())
    verification_scope = references.split(
        '## Verification scope and source-defined criteria', 1
    )[1].split('## AC cardinality and grouping', 1)[0]
    assert 'UC postconditions must be verified in every positive FP/AF scenario' in references
    assert 'independently of a similar check required by an EF\'s AC' in references
    assert 'Positive coverage does not depend on tag assignment.' in references
    assert 'Verify UC postconditions in every positive FP/AF scenario' in translation
    assert '?' not in verification_scope


def test_interpretation_events_preserve_causality_and_timing() -> None:
    """Keep event roles, AC checks and timing evidence distinct."""
    instructions = ' '.join(
        _read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md').split()
    )
    context = ' '.join(
        _read(SKILLS / 'uc-scenario-context' / 'SKILL.md').split()
    )
    assert 'An incoming event or expiry may be the functional trigger and therefore a When' in instructions
    assert 'A response observed from the operation under test is a Then.' in instructions
    assert 'These distinctions do not authorize additional checks or stronger outcomes.' in instructions
    assert 'Preserve every prescribed AC verification, including intermediate checks.' in instructions
    assert 'In Mapping, distinguish initial state, incoming event, observable response, acceptance and completion' in context
    assert 'record relevant conditions, correlation, phase and timing formula' in context
    assert 'existing Functional evidence, Mapping, Oracles, Data requirements and Questions columns' in context
    assert 'add no schema, artifact, state or event dictionary' in context
    assert 'Do not prescribe Python or search suite code to supply that evidence.' in context


def test_interpretation_literal_roles_do_not_create_artificial_data() -> None:
    """Separate functional inputs, implementation details and oracle evidence."""
    data = ' '.join(_read(SKILLS / 'uc-test-data' / 'SKILL.md').split())
    workflow = ' '.join(_read(DOCS / 'uc-workflow.md').split())
    assert 'Use the context\'s justification for each literal parameter at Gherkin level.' in data
    assert 'Do not add a field merely because an implementation API requires it' in data
    assert 'Keep actual setup and implementation data requirements in the report and engineer handoff' in data
    assert 'A supplied example remains provided evidence' in data
    assert 'required literals or usable fixtures' in data
    assert 'Assess documented applicability, relationships and any synthetic permission.' in data
    assert 'Do not reject all examples automatically or equate uncertain live state with a missing documented value.' in data
    assert 'Classify a value by its role in the operation, not by its type or appearance.' in data
    assert 'Input values use D requirements; expected results and timing rules use context evidence/oracles' in data
    assert 'Ogni valore di input applicato' in workflow
    assert 'Oracoli e metadati seguono rispettivamente il contesto e il profilo/gli input autorevoli' in workflow
    assert 'una regola attesa non è un requisito dati da risolvere' in workflow
    assert 'Do not use data TODO markers to conceal missing functional behaviour or oracles' in data


def test_data_comments_are_limited_to_unresolved_placeholders() -> None:
    """Keep concrete-data uncertainties in reports without feature noise."""
    data = _read(SKILLS / 'uc-test-data' / 'SKILL.md')
    instructions = _read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md')
    workflow = _read(DOCS / 'uc-workflow.md')
    template = _read(DOCS / 'workflow-templates' / '02-test-data.template.md')
    assert 'every Scenario or Scenario Outline with an unresolved\n  placeholder' in data
    assert 'not in feature comments' in data
    assert 'remove the data-warning comment when its last placeholder' in data
    assert 'Retain all unresolved report warnings and `bozza` reasons' in data
    assert 'A comment is also required for concrete candidates' not in data
    assert 'Data-warning comments are only for unresolved placeholders' in instructions
    assert 'solo i TODO richiedono commenti nelle feature' in workflow
    assert '`not-applicable`' in data and '`not-applicable`' in template


def test_deployment_locators_do_not_become_functional_step_parameters() -> None:
    """Preserve run configuration and explicit functional-locator exceptions."""
    instructions = _read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md')
    context = _read(SKILLS / 'uc-scenario-context' / 'SKILL.md')
    translation = _read(SKILLS / 'uc-to-feature' / 'SKILL.md')
    assert 'Keep deployment configuration out of steps and Examples' in instructions
    assert 'Python/Behave implementation from the run configuration' in instructions
    assert 'an explicit functional requirement' in instructions
    assert 'not\nweaken an external-domain check' in instructions
    assert 'Distinguish deployment locators from functional requirements' in context
    assert 'Deployment locators from source documents stay in reports' in translation


def test_readme_consultation_is_scoped_operational_context() -> None:
    """Bound README use without granting execution or functional admission."""
    instructions = _read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md')
    translation = _read(SKILLS / 'uc-to-feature' / 'SKILL.md')
    assert '## Project operational context' in instructions
    assert '[README](../../README.md)' in instructions
    assert 'Consult only the relevant sections' in instructions
    assert 'only to the suite type they describe' in instructions
    assert 'does not authorize executing its commands' in instructions
    assert 'links into excluded paths' in instructions
    assert "active workflow's source-admission policy" in instructions
    assert '[README](../../../README.md)' in translation
    assert 'not the whole document by default' in translation
    assert 'report Mapping/Checks sections, separately from functional evidence' in translation
    assert "do not generalize another suite's defaults" in translation
    assert 'record it as an\nimplementation finding' in translation
    assert 'test values from the README still require admission' in translation


def test_given_requires_supported_state_not_assumed_data_fitness() -> None:
    """Separate supported setup, unknown preparation and functional rules."""
    instructions = _read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md')
    context = _read(SKILLS / 'uc-scenario-context' / 'SKILL.md')
    translation = _read(SKILLS / 'uc-to-feature' / 'SKILL.md')
    data = _read(SKILLS / 'uc-test-data' / 'SKILL.md')
    assert 'Every Given must have a supported way to verify or establish its state' in instructions
    assert 'It need not perform an assertion' in instructions
    assert 'invent a preliminary business operation' in instructions
    assert 'Missing preparation evidence is not automatically' in instructions
    assert 'Distinguish a missing setup/observation capability' in context
    assert 'Preserve an explicit UC\n   precondition in Mapping even when its preparation is unknown' in context
    assert 'A\n   data-fitness constraint is not a guaranteed initial state' in translation
    assert 'never invent a\n   preliminary operation' in translation
    assert 'Keep data-fitness requirements distinct from guaranteed initial states' in data
    assert 'a preliminary payment' in data


def test_analyst_activity_routing_separates_review_edit_and_creation() -> None:
    """Keep activity selection independent of input format and branch routing."""
    routing = _read(ROOT / 'docs' / 'workflows' / 'qa-analyst' / 'activity-routing.md')
    rows = _table_rows(routing, '| Activity | Procedure | Allowed output |')
    assert [row[0] for row in rows] == [
        'Review', 'Edit or correct', 'Create from a team-template UC',
        'Create from other documentation or an explicitly supplied migration suite',
    ]
    assert 'Supplied feature files alone do\nnot authorize editing' in routing
    assert 'without a second generic permission question' in routing
    persona = _read(ROOT / 'docs' / 'agent-personas' / 'qa-analyst.md')
    assert 'directly from the user or from the orchestrator' in persona
    assert '../workflows/qa-analyst/activity-routing.md' in persona
    assert '../workflows/qa-analyst/feature-editing.md' in persona
    assert 'ask the user before updating or reworking' not in persona


def test_feature_editing_preserves_scope_and_uc_reconciliation() -> None:
    """Require evidence, scoped writes and honest partial UC reconciliation."""
    editing = _read(ROOT / 'docs' / 'workflows' / 'qa-analyst' / 'feature-editing.md')
    for clause in (
        'Preserve\n  pre-existing changes',
        '**Syntax/style:** preserve functional meaning',
        '**Functional:**',
        'require admitted evidence',
        'through `uc-to-feature`',
        'Unchanged context/data need not be retrieved again',
        'mark the feature and final report\n  `stale`',
        'move the run to `in_progress`',
        'If the registry cannot be updated, report the actual failure',
        'Show old/new step wording or parameter changes',
        'not parser commands',
    ):
        assert clause in editing


def test_generic_documentation_uses_evidence_without_fabricating_uc() -> None:
    """Bound migration evidence while preserving the strict UC source rule."""
    routing = _read(ROOT / 'docs' / 'workflows' / 'qa-analyst' / 'activity-routing.md')
    policy = _read(SKILLS / 'uc-scenario-context' / 'source-policy.md')
    assert '## Common evidence rules (ADR-04)' in routing
    assert 'No feature creation or modification' in routing
    assert 'no invented UC or mandatory UC registry' in routing
    assert 'never input-data placeholders' in routing
    assert 'questions, not proven defects' in routing
    assert 'In the UC workflow, do not use feature files' in policy
    assert 'For non-UC migration only, explicitly supplied executable suites' in policy
    assert 'never applies to UC translation' in policy
    assert 'not as proof of requirements' in policy


def test_review_allows_only_requested_reports_without_self_delegation() -> None:
    """Preserve feature immutability, direct invocation and ACE writer ownership."""
    review = _read(SKILLS / 'review-feature-files' / 'SKILL.md')
    routing = _read(ROOT / 'docs' / 'workflows' / 'qa-analyst' / 'activity-routing.md')
    assert 'never delegate to yourself' in review
    assert 'including a corrected copy at another path' in review
    assert 'Only an explicitly requested Markdown' in review
    assert 'A chat-only request writes no report' in review
    assert 'review report' in routing
    assert 'No generic permission to create other file types' in review
    assert 'never trace files' in routing
    assert 'The orchestrator owns ACE capture, privacy' in routing
    assert 'requested Markdown review or' in _read(
        ROOT / 'docs' / 'agent-personas' / 'qa-analyst.md'
    )


def test_implementation_delegation_requires_orchestrator_readiness_gate() -> None:
    """Remove analyst handoffs and prevent activity completion from opening gates."""
    wrapper = _read(ROOT / '.github' / 'agents' / 'QA-analyst.agent.md')
    metadata = wrapper.split('---', 2)[1]
    assert 'handoffs:' not in metadata
    assert 'Never delegate to yourself or start implementation agents' in wrapper
    routing = _read(ROOT / 'docs' / 'workflows' / 'qa-analyst' / 'activity-routing.md')
    rows = _table_rows(routing, '| Result | Meaning |')
    assert [row[0] for row in rows] == [
        '`review-complete`', '`changes-complete`', '`draft`',
        '`ready-for-development`', '`blocked`',
    ]
    assert 'never introduce these activity labels as new UC schema enums' in routing
    orchestrator = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    assert '## Analyst-result gate (ADR-05)' in orchestrator
    assert 'Require explicit `ready-for-development`' in orchestrator
    assert 'the user explicitly\n  authorizes that partial implementation scope' in orchestrator
    assert 'the final report says `pronta per lo sviluppo`' in orchestrator
    assert 'requested boundary' in orchestrator
    assert 'diagnostic\n  permission for existing tests' in orchestrator


@pytest.mark.parametrize('name', ('QA-orchestrator', 'QA-analyst'))
def test_agent_identity_and_interaction_protocol_are_explicit(name: str) -> None:
    """Keep canonical roles discoverable without removing their existing tools."""
    wrapper = _read(ROOT / '.github' / 'agents' / f"{name}.agent.md")
    metadata = YAML(typ='safe').load(wrapper.split('---', 2)[1])
    assert metadata['name'] == name
    assert 'vscode/askQuestions' in metadata['tools']
    assert 'human-interaction-and-harness-compatibility' in wrapper
    if name == 'QA-orchestrator':
        assert 'agent' in metadata['tools']
        assert 'QA-analyst' in metadata['agents']
    else:
        assert 'edit' in metadata['tools']
        assert 'Never delegate to yourself or start implementation agents' in wrapper


def test_uc_delegation_requires_the_actual_registered_analyst() -> None:
    """Reject invented identities and generic workers masquerading as the analyst."""
    operations = ' '.join(_read(
        ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md'
    ).split())
    for clause in (
        "current harness's registered custom-agent inventory",
        'Use its exact registered identifier',
        'the same configured agent',
        'Never invent a specialist or use a generic/Plan/explore worker',
        'does not establish delegation',
        'Verify and retain the actual invoked agent identity and tool outcome',
    ):
        assert clause in operations
    skill = ' '.join(_read(SKILLS / 'uc-to-feature' / 'SKILL.md').split())
    for clause in (
        'Invoke the actual registered custom agent',
        'Never invent an agent, relabel a generic worker',
        'report a blocker instead of substituting another agent',
        'does not bypass delegation',
    ):
        assert clause in skill


@pytest.mark.parametrize('role', ('qa-orchestrator', 'qa-analyst'))
def test_chat_fallback_preserves_available_tools_and_human_decisions(role: str) -> None:
    """Allow capability-based chat without converting denials or silence to consent."""
    filename = 'operations.md' if role == 'qa-orchestrator' else 'activity-routing.md'
    text = ' '.join(_read(
        ROOT / 'docs' / 'workflows' / role / filename
    ).split())
    for clause in (
        '## Human interaction and harness compatibility',
        'dedicated question tool when available',
        'unavailable or unsupported',
        'main chat' if role == 'qa-orchestrator' else 'main-chat exchanges',
        'wait for an explicit human answer before dependent actions',
        'Do not use chat fallback to bypass a refusal, cancellation or permission denial',
        'Silence, timeout and missing tools',
        'Chat fallback changes only the communication channel',
        'report actual write failures separately' if role == 'qa-analyst'
        else 'Report actual read/write failures separately',
    ):
        assert clause in text


def test_delegated_questions_return_to_orchestrator_without_impersonation() -> None:
    """Preserve paused work and relay real human answers across stateless delegation."""
    analyst = ' '.join(_read(
        ROOT / 'docs' / 'workflows' / 'qa-analyst' / 'activity-routing.md'
    ).split())
    for clause in (
        'return `blocked` to the orchestrator with pending questions',
        'messages in a non-interactive worker transcript',
        'returns actual human answers with their references',
        'Use existing `Questions`/`History` and `open`/`pending-approval` values',
        'missing tools are not `declined`/`rejected`',
        'An unconfirmed output directory is not permission to create a registry',
    ):
        assert clause in analyst
    orchestrator = ' '.join(_read(
        ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md'
    ).split())
    for clause in (
        'resume the actual registered `QA-analyst` with the exact answers',
        'their message references, current approvals, checkpoint and stable UC identity/paths',
        'a new self-contained invocation',
        'do not assume Local subagents retain conversation state',
        'without restarting completed work or creating another writer',
    ):
        assert clause in orchestrator


def test_uc_fallback_keeps_persistence_source_approval_and_continuity() -> None:
    """Keep chat as a channel rather than a read-only mode or an approval shortcut."""
    workflow = ' '.join(_read(DOCS / 'uc-workflow.md').split())
    for clause in (
        'Il fallback alla chat non equivale a una richiesta chat-only o read-only',
        'Registrare le risposte reali e i riferimenti umani in Questions e History',
        'tramite il [protocollo di interazione]',
    ):
        assert clause in workflow
    policy = _read(SKILLS / 'uc-scenario-context' / 'source-policy.md')
    assert 'human-interaction-and-harness-compatibility' in policy
    assert 'with the dedicated question tool' not in policy
    skill = _read(SKILLS / 'uc-to-feature' / 'SKILL.md')
    assert 'When questions cannot be asked' not in skill
    assert 'including its chat fallback' in skill
    data = _read(SKILLS / 'uc-test-data' / 'SKILL.md')
    assert 'including chat fallback or orchestrator mediation' in data


def test_interaction_acceptance_cases_remain_expected_not_observed() -> None:
    """Retain the classic-harness acceptance matrix without claiming agent runs."""
    text = _read(DOCS / 'uc-workflow-validation.md')
    rows = _table_rows(text, '| Caso | Richiesta o stato | Risultato atteso |')
    assert [row[0] for row in rows] == [f"A-{number:02d}" for number in range(1, 21)]
    assert all(all(cell for cell in row) for row in rows)
    assert 'non risultati osservati' in text


def test_uc_identity_survives_new_ace_requests_without_schema_migration() -> None:
    """Keep stable UC report identity separate from Jira and per-request traces."""
    workflow = _read(DOCS / 'uc-workflow.md')
    for clause in (
        '### Identita distinte (ADR-07)',
        'resta stabile quando si riprende la stessa run',
        "ne l'ACE `task_id` della particolare richiesta",
        'non rinominare directory',
        'senza nuovi campi o invalidazioni',
        'template e report storici mantengono i campi e i valori esistenti',
    ):
        assert clause in workflow


@pytest.mark.parametrize('number', range(2, 61))
def test_qa_decisions_are_recorded_as_accepted(number: int) -> None:
    """Keep each agreed ADR discoverable with a link to its operational owner."""
    matches = list((ROOT / 'docs' / 'adr').glob(f"ADR-{number:02d}-*.md"))
    assert len(matches) == 1
    text = _read(matches[0])
    assert '- Status: Accepted' in text
    assert '## Decision' in text
    assert '## Consequences' in text
    assert re.search(r'\[[^\]]+\]\(\.\./', text)


def test_engineer_routing_and_review_permissions() -> None:
    """Keep review read-only and direct engineer use free from self-delegation."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-engineer' / 'implementation.md')
    rows = _table_rows(workflow, '| Activity | Behavior | Allowed output |')
    assert [row[0] for row in rows] == [
        'Review', 'Implement or extend', 'Fix or refactor',
    ]
    assert 'Review can examine incomplete code or draft features' in workflow
    assert 'No corrected copies of code' in workflow
    review = _read(SKILLS / 'review-behave-steps' / 'SKILL.md')
    assert 'never self-delegate' in review
    assert 'Only an explicitly requested Markdown report' in review
    assert 'Chat-only requests write\n   no report' in review
    assert 'Other file types creation-only' not in review


def test_engineer_readiness_scope_and_utility_ownership() -> None:
    """Require real functional inputs and keep helpers with their specialist."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-engineer' / 'implementation.md')
    for clause in (
        'Check these even when invoked directly',
        'Stop affected implementation on unresolved functional requirements',
        'never self-delegate',
        'Existing-test maintenance does not require a new UC run',
        'Blueprints supply technical patterns, not product requirements',
        'Python-utility-engineer owns new reusable helpers',
        'both suite-local and shared',
    ):
        assert clause in text
    assert 'suite wiring in `environment.py`' in text
    profile = _read(ROOT / '.github' / 'profiles' / 'behave-steps.profile.yaml')
    assert 'suite_utility_path_template: src/<test-type>/<suite>/utility' in profile
    assert 'suite_utility_path_template: src/integration/' not in profile


def test_engineer_parallelism_requires_disjoint_writers() -> None:
    """Keep common files single-owner and check semantic binding collisions."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-engineer' / 'implementation.md')
    assert 'only when write sets are disjoint' in text
    assert 'shared files have one\nwriter' in text
    assert 'Matching patterns may overlap' in text
    orchestrator = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    assert '## Engineer ownership and result gate (ADR-14 through ADR-19)' in orchestrator
    assert 'group or serialize overlapping work' in orchestrator
    assert 'one-engineer-per-feature parallelism, isolation' not in orchestrator


def test_engineer_and_utility_return_without_running_tests_or_handoffs() -> None:
    """Require runner-approved verification, not imaginary specialist executions."""
    for name in ('QA-engineer', 'Python-utility-engineer'):
        text = _read(ROOT / '.github' / 'agents' / f'{name}.agent.md')
        assert 'handoffs:' not in text.split('---', 2)[1]
    utility = _read(ROOT / '.github' / 'agents' / 'Python-utility-engineer.agent.md')
    assert 'do not execute them' in utility
    assert 'Do NOT execute unit tests, shell commands' in utility
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-engineer' / 'implementation.md')
    assert '`review-complete`, `implemented-not-run`, `partial` or `blocked`' in text
    assert 'no indirect test execution through delegation' in text
    assert 'do not write ACE trace files' in text
    runner = _read(ROOT / 'docs' / 'agent-personas' / 'qa-runner.md')
    assert 'Utility unit tests or expanded commands' in runner
    assert 'require command approval before execution' in runner


def test_runner_modes_and_optional_fixes_are_explicit() -> None:
    """Keep execution and diagnosis from silently authorizing code corrections."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-runner' / 'execution.md')
    modes = _table_rows(text, '| Mode | Allowed actions | After an unresolved suite failure |')
    assert [row[0] for row in modes] == ['Execute', 'Diagnose', 'Execute with fixes']
    assert 'no code fixes' in modes[0][1]
    assert 'additional execution needs an approved plan' in modes[1][1]
    assert 'A missing answer is not fix authorization' in text
    assert '**go directly to report**' in text
    assert 'do\nnot ask redundantly' in text
    assert 'The user may stop/decline the loop' in text


def test_runner_plan_covers_scope_effects_and_reusable_consent() -> None:
    """Require concrete approval without repeatedly asking for unchanged reruns."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-runner' / 'execution.md')
    for clause in (
        'interpreter/tool, working directory',
        'Explicit effective environment',
        'potential effects on external systems',
        'Unique run/attempt artifact destinations',
        'Use the dedicated question tool to approve the plan',
        'Material command, interpreter, selector, environment',
        'Fixed-plan reruns can reuse consent only',
        'repeatability/data preparation is established and approved',
        'same shell process',
    ):
        assert clause in text


def test_runner_results_require_complete_current_evidence() -> None:
    """Keep zero failures, old artifacts and unexplained retries from clean passes."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-runner' / 'execution.md')
    states = _table_rows(text, '| Result | Meaning |')
    assert [row[0] for row in states] == [
        '`passed`', '`failed`', '`blocked`', '`inconclusive`',
    ]
    for clause in (
        'Exit code alone is insufficient',
        'including zero tests',
        'Expected excluded tests outside the agreed scope do not fail',
        'Unknown counts remain\nunknown',
        'do not claim a new passing verification',
        'classify current verification as inconclusive, not clean',
        'relevant source/configuration changes during execution',
    ):
        assert clause in text


def test_runner_fix_budget_starts_after_initial_failure_and_cannot_reset() -> None:
    """Require five bonus cycles after attempt zero, with early reporting allowed."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-runner' / 'execution.md')
    for clause in (
        'initial failed execution is **attempt 0**, outside the bonus budget',
        'bonus fix attempts numbered 1 through 5',
        'at most six normal verification executions',
        'Starting a bonus\nattempt reserves its slot',
        'do not\nreset the counter by redelegating',
        'They require a separately\n  approved finite budget',
        'they cannot replenish bonus',
        'No need to consume the five attempts',
        'After bonus attempt 5 fails, stop and report',
    ):
        assert clause in text
    orchestrator = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    assert '## Runner activity and plan gate (ADR-20 through ADR-25)' in orchestrator
    assert 'Keep its counter across delegations' in orchestrator
    assert 'five-iteration' not in orchestrator


def test_runner_artifacts_processes_and_local_commands_are_isolated() -> None:
    """Preserve per-attempt evidence and avoid duplicate runs after wait timeouts."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-runner' / 'execution.md')
    for clause in (
        'Never delete shared result directories',
        'retrieve the original process result',
        'terminate only the exact owned',
        'Never kill by process name',
        'No HTML report\ngeneration/server',
    ):
        assert clause in text
    instructions = _read(ROOT / '.github' / 'instructions' / 'run-tests.instructions.md')
    assert 'src\\integration\\$suite' in instructions
    assert 'src/bdd' not in instructions
    assert 'Remove-Item' not in instructions
    assert '<Test rule>' not in instructions
    assert 'Resolve-Path -LiteralPath' in instructions
    assert 'reports\\junit\\$suite-uat\\$runId\\$attemptId' in instructions
    assert '-f allure_behave.formatter:AllureFormatter -o $outDir' in instructions
    assert '$testExit = $LASTEXITCODE' in instructions
    readme = _read(ROOT / 'README.md')
    local = readme.split('## Esecuzione locale', 1)[1].split('### GPD Cucumber.js', 1)[0]
    assert 'Remove-Item' not in local
    assert 'rm -rf' not in local
    assert '--junit-directory=$junitDir' in local
    assert 'reports/allure-results/<suite>-<env>/<run-id>/<attempt-id>' in readme
    assert 'docs/workflows/qa-runner/execution.md' in readme
    assert (ROOT / 'src' / 'integration' / 'wisp').is_dir()
    assert (ROOT / 'src' / 'integration' / 'fdr').is_dir()


def test_runner_launch_examples_bind_interpreter_and_propagate_status() -> None:
    """Keep dedicated-shell examples explicit about launch and final exit state."""
    instructions = _read(ROOT / '.github' / 'instructions' / 'run-tests.instructions.md')
    readme = _read(ROOT / 'README.md')
    local = readme.split('## Esecuzione locale', 1)[1].split('### GPD Cucumber.js', 1)[0]
    for text, expected in ((instructions, 2), (local, 3)):
        blocks = [
            block for block in re.findall(r'```powershell\n(.*?)```', text, re.DOTALL)
            if '& $python -m behave' in block
        ]
        assert len(blocks) == expected
        for block in blocks:
            assert '-CommandType Application -ErrorAction Stop' in block
            assert '$ErrorActionPreference = "Stop"' in block
            assert '$PSNativeCommandUseErrorActionPreference = $false' in block
            assert block.index('$LASTEXITCODE = $null') < block.index('& $python')
            assert re.search(
                r'& \$python -m behave[^\n]*(?:`\n[^\n]*)*\n'
                r'\$testExit = \$LASTEXITCODE\n'
                r'if \(\$null -eq \$testExit\) \{ throw "[^"]+" \}\n'
                r'exit \$testExit\n',
                block,
            )
    bash_blocks = [
        block for block in re.findall(r'```bash\n(.*?)```', local, re.DOTALL)
        if '"$python" -m behave' in block
    ]
    assert len(bash_blocks) == 3
    for block in bash_blocks:
        assert 'command -v "$python"' in block
        assert '"$python" -m behave' in block
        assert 'test_exit=$?\nexit "$test_exit"' in block
    assert 'interactive terminal' in instructions
    assert 'failure to start' in instructions


def test_runner_catalog_resolution_preserves_tags_and_legacy_identity() -> None:
    """Resolve catalog entries without forbidding local suites or merging identities."""
    text = _read(ROOT / '.github' / 'instructions' / 'run-tests.instructions.md')
    for clause in (
        '`behave_path`', '`tags`', '`envs`', '`needs_playwright`',
        '`fdr` and `fdr3` are distinct suites', 'local unregistered suites',
        '`Invoke-Expression`/`eval`', 'Record deliberate partial selection',
    ):
        assert clause in text
    catalog = json.loads(_read(ROOT / '.github' / 'nrt-suites.json'))
    suites = {suite['id']: suite for suite in catalog['suites']}
    assert suites['fdr3']['behave_path'] == 'src/integration/fdr3'
    assert suites['wisp']['tags'] == suites['fdr3']['tags'] == ['@runnable']
    assert suites['checkout']['tags'] == ['@e2e', '~@skip']
    readme = _read(ROOT / 'README.md')
    assert '$tagArgs = @("--tags=@e2e", "--tags=~@skip")' in readme
    assert 'tag_args=("--tags=@e2e" "--tags=~@skip")' in readme


def test_runner_capture_distinguishes_outcome_and_persistence() -> None:
    """Require actual output references and prevent fictional files or unsafe transfers."""
    text = ' '.join(_read(
        ROOT / '.github' / 'instructions' / 'run-tests.instructions.md'
    ).split())
    for clause in (
        'retained tool/session stdout/stderr', 'not proof that a file was written',
        'not an implicit log file', 'specify encoding/path',
        'Distinguish test outcome from capture/artifact-write/report failures',
        'Use only actual paths/references', 'authorized protected location',
    ):
        assert clause in text


def test_runner_effective_configuration_does_not_invent_environment_proof() -> None:
    """Require selector precedence and document the actual Checkout loader."""
    text = ' '.join(_read(
        ROOT / '.github' / 'instructions' / 'run-tests.instructions.md'
    ).split())
    for clause in (
        'their precedence', 'framework defaults and hooks',
        'not secret values or a whole environment dump',
        'Do not assume `TARGET_ENV` alone proves',
        "do not clear the user's entire environment",
    ):
        assert clause in text
    readme = _read(ROOT / 'README.md')
    local = readme.split('## Esecuzione locale', 1)[1].split(
        '### E2E \n', 1
    )[1].split('### GPD', 1)[0]
    assert '$env:TARGET_ENV = "uat"' in local
    assert 'export TARGET_ENV=uat' in local
    assert 'non usa `ENV_FILE`' in local
    assert '$env:ENV_FILE' not in local and 'export ENV_FILE' not in local
    assert '$env:ENV_FILE' not in readme and 'export ENV_FILE' not in readme
    assert 'checkout-dev' not in local
    assert (ROOT / 'src' / 'e2e' / 'checkout' / 'uat.yaml').is_file()
    loader = _read(ROOT / 'src' / 'conf' / 'configuration.py')
    assert "os.getenv('TARGET_ENV', 'uat').lower()" in loader


def test_runner_preflight_and_remote_recovery_additions_remain_last() -> None:
    """Keep scoped readiness and uncertain remote outcomes outside implicit permissions."""
    text = ' '.join(_read(
        ROOT / '.github' / 'instructions' / 'run-tests.instructions.md'
    ).split())
    for clause in (
        'imports, version checks and credential probes',
        'not permission to install', 'Possessing credentials does not authorize',
        'does not roll back a request', 'unknown remote outcomes',
        'completion/idempotency/repeatability', 'Remote observation and cleanup',
        'No automatic rollback, broad deletion', 'does not reset the bonus budget',
    ):
        assert clause in text
    assert text.index('## Proportionate preflight') > text.index('## Effective configuration')
    assert text.index('## Interrupted mutations') > text.index('## Proportionate preflight')
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-runner' / 'execution.md')
    assert 'Local process termination is not remote rollback' in workflow
    assert 'static inspection does not authorize probes' in workflow


def test_runner_error_reports_do_not_require_fixes_or_expand_write_scope() -> None:
    """Allow report updates after declined fixes, never code or ACE edits."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-runner' / 'execution.md')
    for clause in (
        'whether the loop was skipped, declined, stopped',
        'reuse the same failure report',
        'Successful work needs no standalone success report',
        'without evidence of suite errors needs chat',
        'Report\nediting permission does not extend to features',
        'On failed persistence, return the actual error',
        'the runner writes no ACE files',
        'No automatic invocation of QA-closer',
    ):
        assert clause in text
    wrapper = _read(ROOT / '.github' / 'agents' / 'QA-runner.agent.md')
    metadata = wrapper.split('---', 2)[1]
    assert 'edit/createFile' in metadata
    assert 'edit/editFiles' in metadata
    assert 'agents: [QA-engineer]' in metadata
    assert 'model: Claude Sonnet 5.5\n' in metadata
    assert 'handoffs:' not in metadata
    assert 'first failure is attempt 0' in wrapper


def test_orchestrator_activity_routing_is_independent_from_branch_mode() -> None:
    """Route scoped requests without a mandatory analyst or full pipeline."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    rows = _table_rows(text, '| Requested activity | Entry and route | Stop boundary |')
    assert [row[0] for row in rows] == [
        'Explain or explore', 'Review features', 'Review Python steps',
        'Create or edit features', 'Implement or fix test code',
        'Diagnose or execute tests', 'Documentation or publication closure',
        'Complete suite work',
    ]
    assert 'QA-engineer in review mode' in rows[2][1]
    assert 'QA-runner in the requested mode' in rows[5][1]
    assert 'no implicit implementation or closure' in rows[5][2]
    assert 'Functional requirements/scenario changes or uncertainty return to the analyst' in text
    persona = _read(ROOT / 'docs' / 'agent-personas' / 'qa-orchestrator.md')
    assert '../workflows/qa-orchestrator/operations.md' in persona
    assert 'Always start with the analyst' not in persona
    assert '**On success**: delegate' not in persona
    routing = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'session-routing.md')
    assert '[operational activity routing](operations.md)' in routing


def test_orchestrator_resumption_reconciles_progress_and_active_owners() -> None:
    """Preserve partial artifacts and ownership before retrying interrupted work."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    for clause in (
        'Objective, activity mode, deliverable and explicit stopping point',
        'Exact read/write scope',
        'remaining bonus/diagnostic budgets',
        'completed, partial, blocked or delegation',
        'original writer/process is still active',
        'release/transfer ownership before resuming',
        'No mandatory new tracking file',
        'restart at the last established step',
        'Independent chat requests get a new ACE ID',
    ):
        assert clause in text


def test_orchestrator_propagates_revocation_without_undo_claims() -> None:
    """Make latest scoped consent authoritative, not an obsolete initial PR request."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    for clause in (
        'latest explicit applicable decision supersedes an earlier one',
        'An earlier PR request does not survive a later',
        'Pass the updated decisions to every affected delegate',
        'stop future affected actions',
        'do not claim a completed push/PR was undone',
        'Never ask again merely to overturn an explicit refusal',
        'same still-valid scope/environment/effects',
    ):
        assert clause in text
    persona = _read(ROOT / 'docs' / 'agent-personas' / 'qa-orchestrator.md')
    assert 'always pass `create_pr: true`' not in persona
    assert 'Latest explicit applicable authorization wins' in persona


def test_orchestrator_invalidation_is_scoped_and_parallel_resources_are_safe() -> None:
    """Reassess relevant dependencies without treating file isolation as data isolation."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    rows = _table_rows(text, '| Change or dependency | Required reassessment |')
    assert len(rows) == 5
    assert 'Analyst readiness' in rows[0][1]
    assert 'runner verification' in rows[1][1]
    assert 'do not indiscriminately invalidate tests' in rows[2][1]
    assert 'no whole-task passing claim' in rows[3][1]
    assert 'serialize if unsafe or uncertain' in rows[4][1]
    assert 'File-disjoint engineers do not imply safe parallel suite execution' in text
    assert 'Do not run verification concurrently with relevant' in text
    assert 'targeted fresh checks' in text


def test_orchestrator_completion_and_documentation_do_not_force_publication() -> None:
    """Keep README assessment independent from automatic closer or Git actions."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    for clause in (
        'Activity completion is not publication',
        'even without a commit',
        'restricted agents return requirements for an',
        'Invoke QA-closer only for an actual assigned',
        'Successful\nwork needs no standalone success report',
        'Documentation-only closer work does not',
    ):
        assert clause in text
    closer = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    assert 'For a documentation-only assignment' in closer
    assert 'never authorizes Git\npublication' in closer
    wrapper = _read(ROOT / '.github' / 'agents' / 'QA-orchestrator.agent.md')
    assert 'edit/createFile' in wrapper.split('---', 2)[1]
    assert 'They never authorize test/feature edits' in wrapper
    readme = _read(ROOT / 'README.md')
    assert 'docs/workflows/qa-orchestrator/operations.md' in readme


def test_orchestrator_ace_recovery_does_not_replay_qa_or_publication() -> None:
    """Retain privacy ordering and blocked-stage recovery without changing ACE runtime."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    for clause in (
        'Track QA result separately from ACE completion',
        'not new ACE\nschema enums',
        'Stop ACE processing\non failure',
        'before retrying',
        'do not blindly repeat a possibly completed counter/reflection',
        'separate correction-trace procedure',
        'do not rerun tests, commits, pushes or PRs',
        'Do not change runtime/scripts/playbooks',
    ):
        assert clause in text
    persona = _read(ROOT / 'docs' / 'agent-personas' / 'qa-orchestrator.md')
    assert 'scripts\\ace-addons\\privacy\\finalize-task.js <task_id>' in persona
    assert persona.index('privacy\\finalize-task.js') < persona.index('update_counters.js')
    assert persona.index('update_counters.js') < persona.index('check_threshold.js')
    assert 'only gh/ace/warden' in persona


def test_utility_modes_do_not_turn_review_into_implementation() -> None:
    """Keep utility reviews read-only even when code edits are available."""
    text = _read(ROOT / 'docs' / 'workflows' / 'python-utility-engineer' / 'implementation.md')
    rows = _table_rows(text, '| Activity | Required behaviour | Allowed output |')
    assert [row[0] for row in rows] == ['Review', 'Implement or extend', 'Fix or refactor']
    assert 'only an explicitly requested Markdown report' in rows[0][2]
    assert 'do not create corrected copies elsewhere' in text
    assert 'Explanation-only requests\nremain in chat' in text
    assert 'Supplied files alone do\nnot authorize editing' in text
    wrapper = _read(ROOT / '.github' / 'agents' / 'Python-utility-engineer.agent.md')
    assert '../../docs/agent-personas/python-utility-engineer.md' in wrapper
    assert '../../docs/workflows/python-utility-engineer/implementation.md' in wrapper


def test_utility_direct_inputs_and_error_contract_are_required() -> None:
    """Require technical evidence without inventing business behaviour or forms."""
    text = _read(ROOT / 'docs' / 'workflows' / 'python-utility-engineer' / 'implementation.md')
    for clause in (
        'even when invoked directly',
        'Supported behaviour, input/output types/shapes, errors',
        'observable behaviour and interfaces to preserve',
        'not proof of an unspecified product requirement',
        'not a nonexistent delegation packet',
        'Ask only about material gaps',
        'Do not guess business',
        'meaningful underlying failure information',
    ):
        assert clause in text


def test_utility_write_scope_includes_exports_without_outside_scope_escape() -> None:
    """Bound local/shared ownership, docs and tests without accepting generic expansion."""
    text = _read(ROOT / 'docs' / 'workflows' / 'python-utility-engineer' / 'implementation.md')
    for clause in (
        'src/<test-type>/<suite>/utility',
        'related package exports',
        'For a review only the explicitly requested Markdown report is writable',
        'including `environment.py`',
        'Generic confirmation of an outside-scope request does not expand this role',
        'Shared utilities, exports and unit-test files need one writer',
        'Preserve\npre-existing edits',
        "Do not independently edit a caller's step/hook",
    ):
        assert clause in text
    engineer = _read(ROOT / 'docs' / 'workflows' / 'qa-engineer' / 'implementation.md')
    assert '../python-utility-engineer/implementation.md' in engineer
    assert 'remaining caller is an integration blocker' in engineer


def test_utility_compatibility_covers_observables_and_migration_ownership() -> None:
    """Keep unchanged signatures from hiding incompatible returns, errors or side effects."""
    text = _read(ROOT / 'docs' / 'workflows' / 'python-utility-engineer' / 'implementation.md')
    for clause in (
        'public API/exports and relevant call sites',
        'disclose uninspected/dynamic consumers',
        'return shapes',
        'exceptions, missing/null/empty inputs, argument mutation',
        'caching/shared state, lifecycle and side effects',
        'obtain explicit approval for that break',
        'Migrate only owned utility consumers',
        'If incompatible consumers remain, return `partial` or `blocked`',
    ):
        assert clause in text


def test_utility_unit_tests_are_isolated_and_never_executed_by_specialist() -> None:
    """Require genuine isolated cases and honest status without granting execution tools."""
    text = _read(ROOT / 'docs' / 'workflows' / 'python-utility-engineer' / 'implementation.md')
    states = _table_rows(text, '| Result | Meaning |')
    assert [row[0] for row in states] == [
        '`review-complete`', '`implemented-not-run`', '`partial`', '`blocked`',
    ]
    for clause in (
        'controlled mocks/fakes/temporary inputs',
        'Do not introduce real credentials, implicit network/service access',
        'Avoid tautological assertions',
        'Do not execute unit tests, imports, compilation',
        'otherwise state the unresolved setup',
        'tests written separately from tests proposed but not executed',
        'a failed save\nis not a saved deliverable',
    ):
        assert clause in text
    metadata = _read(ROOT / '.github' / 'agents' / 'Python-utility-engineer.agent.md').split('---', 2)[1]
    assert 'model: GPT-5.3-Codex\n' in metadata
    assert 'user-invocable: true' in metadata
    assert 'execute' not in metadata
    assert 'agents:' not in metadata
    assert 'handoffs:' not in metadata


def test_utility_loading_readme_and_ace_follow_existing_authorities() -> None:
    """Align reuse documentation and instruction loading without inventing an ACE role."""
    text = _read(ROOT / 'docs' / 'workflows' / 'python-utility-engineer' / 'implementation.md')
    for module in ('config', 'rest', 'json', 'soap'):
        assert f'../../../src/utility/{module}/README.md' in text
    for clause in (
        'consult all four module entrypoints',
        'Return a reuse-only recommendation',
        'After coherent implementation changes assess the relevant README',
        'return broader needs to the caller/user',
        'not an autonomous configured ACE participant',
        "Do not read\nanother role's scoped lessons",
        'consciously\nassessed friction',
        'the orchestrator owns capture',
    ):
        assert clause in text
    instructions = _read(ROOT / 'AGENTS.md')
    assert '| `Python-utility-engineer` | [`python-scripts.instructions.md`]' in instructions
    assert 'docs/workflows/python-utility-engineer/implementation.md' in instructions
    readme = _read(ROOT / 'README.md')
    assert 'docs/workflows/python-utility-engineer/implementation.md' in readme


def test_behave_organization_is_contextual_not_a_mandatory_refactor() -> None:
    """Keep cohesive small suites valid and avoid unrelated file reshuffling."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md').split())
    for clause in (
        'A small cohesive suite may use one step file',
        '`common_steps.py` and scenario-numbered files are optional conventions',
        "does not restrict the binding's loaded visibility",
        'do not sacrifice cohesion',
        'Do not rename/reorganize unrelated files',
    ):
        assert clause in text
    assert 'Do not place all step definitions in a single file' not in text


def test_behave_binding_checks_include_kinds_matchers_conversions_and_consumers() -> None:
    """Distinguish legitimate cross-kind bindings from overlapping loaded patterns."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md').split())
    for clause in (
        'actual loaded binding scope',
        'active matcher, parameter names/conversions and function signature together',
        'identical text under Given and When can be intentional',
        'generic `step` registrations across kinds',
        'Do not globally change `use_step_matcher`',
        'inspect affected feature usage, including outlines',
        'not prove runtime uniqueness',
        'one write owner',
    ):
        assert clause in text


def test_behave_context_state_and_cleanup_keep_lifecycle_ownership() -> None:
    """Preserve framework state and original failures across isolated scenarios."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md').split())
    for clause in (
        'attributes produced/consumed',
        'do not indiscriminately clear `context`',
        'not module globals, mutable class state or default arguments',
        'each Scenario Outline row as an independent scenario',
        'never rely on scenario execution order',
        'Distinguish resetting data from releasing',
        'failure paths and partial initialization',
        'Preserve the original test failure when cleanup also fails',
        'report the cleanup error explicitly',
        "engineer's authorization/ownership contract",
    ):
        assert clause in text


def test_behave_profile_is_valid_yaml_with_explicit_existing_readmes() -> None:
    """Parse the actual profile and require concrete unique documentation files."""
    profile_path = ROOT / '.github' / 'profiles' / 'behave-steps.profile.yaml'
    profile = YAML(typ='safe').load(_read(profile_path))
    assert set(profile) == {'shared_utility_documentation', 'suite_utility_path_template'}
    paths = profile['shared_utility_documentation']
    assert paths == [
        'src/utility/README.md',
        'src/utility/config/README.md',
        'src/utility/rest/README.md',
        'src/utility/json/README.md',
        'src/utility/soap/README.md',
    ]
    assert all((ROOT / path).is_file() for path in paths)
    assert profile['suite_utility_path_template'] == 'src/<test-type>/<suite>/utility'
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md').split())
    for clause in (
        'Resolve profile paths from the repository root',
        'missing, malformed or unreadable profile/required document',
        'a new authorized utility directory need not already exist',
        'does not require migrating existing legacy utility locations',
        'Ask about material behaviour, compatibility, ownership or path ambiguity',
        'profile paths do not authorize',
    ):
        assert clause in text


def test_behave_assertions_preserve_full_outcomes_and_structured_inputs() -> None:
    """Protect multi-property and negative checks from quotas or guessed data."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md').split())
    for clause in (
        'all necessary assertions',
        'Assertion count is not a target',
        'not merely reassert a value the test itself prepared',
        'Do not reject intentionally invalid input locally',
        '`context.table` and `context.text`',
        'all relevant rows',
        'missing, null, empty and intentionally invalid data',
        'leading-zero identifiers',
        'Do not edit Gherkin just to fit an implementation',
    ):
        assert clause in text


def test_behave_waits_and_diagnostics_do_not_repeat_mutations_or_expand_execution() -> None:
    """Require bounded observation and safe failures without new role permissions."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md').split())
    for clause in (
        'condition-based waits with finite timeouts',
        'Never repeat a payment/create/delete',
        'shared-resource isolation are explicit execution-plan concerns',
        'Generate random data only where requirements permit',
        'Redact credentials, tokens and personal data',
        'do not dump whole payloads/responses/context',
        'retry-until-green',
        'do not grant test execution, environment probes or package installation',
    ):
        assert clause in text
    additions = [text.index(f'(ADR-{number}, addition)') for number in (42, 43)]
    assert additions[0] < additions[1]
    assert text.index('(ADR-41)') < additions[0]
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-engineer' / 'implementation.md')
    assert 'ADR-38 through ADR-43' in workflow
    assert 'do not expand writing or execution permissions' in workflow


def test_gherkin_empty_cell_contract_is_explicit_across_role_handoffs() -> None:
    """Require None interpretation without falsely claiming automatic parser conversion."""
    instructions = ' '.join(_read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md').split())
    for clause in (
        'MUST mean intentional `null`',
        "Python `None` at the binding's input interpretation boundary",
        'parser does not perform the required conversion automatically',
        'a matcher rejecting empty input does not satisfy the contract',
        'before type conversion, request construction or assertions',
        'not silently omit the field',
        'Do not use truthiness (`value or None`)',
        'not already implemented or executed Python',
        'not an automatic migration',
    ):
        assert clause in instructions
    behave = _read(ROOT / '.github' / 'instructions' / 'behave-steps.instructions.md')
    assert 'an empty Examples cell MUST become Python `None`' in behave
    assert 'genuine empty cell and non-null controls' in behave
    engineer = _read(ROOT / 'docs' / 'workflows' / 'qa-engineer' / 'implementation.md')
    assert 'accept raw empty outline text and interpret it as Python `None`' in engineer
    analyst = _read(ROOT / 'docs' / 'workflows' / 'qa-analyst' / 'activity-routing.md')
    assert 'requiring conversion to Python `None`' in analyst
    data = _read(SKILLS / 'uc-test-data' / 'SKILL.md')
    assert 'An intentional null from the requirements is not a TODO' in data
    assert 'this is not an automatic Behave conversion' in data


def test_gherkin_parser_supplies_empty_text_not_none_to_the_binding() -> None:
    """Expose the real parser boundary so documented null decoding cannot be assumed."""
    feature = parse_feature(
        'Feature: Abstract null boundary\n'
        '  Scenario Outline: Input interpretation\n'
        '    When the value "<value>" is supplied\n'
        '    Then its meaning is checked\n'
        '    Examples:\n'
        '      | value         |\n'
        '      |               |\n'
        '      | 0             |\n'
        '      | false         |\n'
        '      | 001           |\n'
        '      | null          |\n'
        '      | __TODO_D001__ |\n'
    )
    outline = feature.scenarios[0]
    assert [row.cells[0] for row in outline.examples[0].table.rows] == [
        '', '0', 'false', '001', 'null', '__TODO_D001__',
    ]
    assert outline.scenarios[0].steps[0].name == 'the value "" is supplied'
    assert len(outline.scenarios) == 6
    assert '001' in outline.scenarios[3].steps[0].name
    assert '__TODO_D001__' in outline.scenarios[5].steps[0].name


def test_gherkin_outline_simplification_preserves_cases_tags_and_binding_impact() -> None:
    """Keep constant-column cleanup conditional on actual semantic equivalence."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md').split())
    for clause in (
        'candidate for simplification, not an unconditional edit',
        'Examples blocks, tags, coverage/source associations',
        'data tables and docstrings',
        'Preserve lexical values and the null contract',
        'do not silently collapse distinct rows or tagged Examples blocks',
        'otherwise retain the outline',
        'report old/new wording, generated-case and tag changes',
    ):
        assert clause in text
    feature = parse_feature(
        'Feature: Abstract tagged coverage\n'
        '  Scenario Outline: Repeated values with different selection\n'
        '    When the value "<value>" is supplied\n'
        '    Then the result is observed\n'
        '    @group_a\n'
        '    Examples: First coverage\n'
        '      | value |\n'
        '      | same  |\n'
        '    @group_b\n'
        '    Examples: Second coverage\n'
        '      | value |\n'
        '      | same  |\n'
    )
    outline = feature.scenarios[0]
    assert len(outline.examples) == 2
    assert [list(example.tags) for example in outline.examples] == [
        ['group_a'], ['group_b'],
    ]
    assert len(outline.scenarios) == 2


def test_gherkin_identity_survives_reordering_with_bounded_source_access() -> None:
    """Preserve IDs and require admitted allocation rather than forbidden suite scans."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md').split())
    for clause in (
        'retain existing identifiers even when scenario order changes',
        'without renumbering existing scenarios or recycling',
    ):
        assert clause in text
    for clause in (
        "within the active workflow's admitted reading scope",
        'obtain an authoritative allocation/confirmation',
        'do not bypass those rules',
        'Report exhausted numeric ranges',
        'an old-to-new identity mapping',
    ):
        assert clause in text


def test_gherkin_profile_regexes_compile_with_consistent_examples() -> None:
    """Validate Python regex syntax, named groups and filename/tag identity relations."""
    profile = YAML(typ='safe').load(_read(ROOT / '.github' / 'profiles' / 'gherkin.profile.yaml'))
    assert profile['regex_dialect'] == 'python_re'
    filename = profile['filename']
    tags = profile['tags']['dynamic_tags']
    file_pattern = re.compile(filename['regex'])
    feature_pattern = re.compile(tags['feature_regex'])
    scenario_pattern = re.compile(tags['scenario_regex'])
    file_match = file_pattern.fullmatch(filename['example'])
    feature_match = feature_pattern.fullmatch(tags['feature_tag_example'])
    scenario_match = scenario_pattern.fullmatch(tags['scenario_tag_example'])
    assert file_match and feature_match and scenario_match
    assert set(file_pattern.groupindex) == set(filename['regex_groups'])
    assert set(feature_pattern.groupindex) == {'suite', 'feature_progressive', 'short_feature'}
    assert set(scenario_pattern.groupindex) == {'suite', 'feature_progressive', 'scenario_progressive'}
    assert file_match['suite'].lower() == feature_match['suite'] == scenario_match['suite']
    assert file_match['feature_progressive'] == feature_match['feature_progressive']
    assert file_match['feature_progressive'] == scenario_match['feature_progressive']
    assert file_match['feature'][0].isupper()
    assert feature_match['short_feature'][0].isupper()
    assert len(feature_match['short_feature'].split('_')) <= tags['regex_groups']['short_feature']['word_limit']
    assert scenario_match['scenario_progressive'] == '01'
    assert 'stable on maintenance' in tags['regex_groups']['scenario_progressive']['description']
    assert 'tracking_comment' not in profile


def test_gherkin_profile_separates_required_and_open_tags() -> None:
    """Keep tag levels and exclusive choices distinct from optional labels."""
    profile = YAML(typ='safe').load(_read(ROOT / '.github' / 'profiles' / 'gherkin.profile.yaml'))
    fixed = profile['tags']['fixed_tags']
    assert fixed['feature_suite_type']['required'] is True
    assert fixed['scenario_execution']['required'] is True
    assert set(fixed['scenario_execution']['choose_exactly_one']) == {'@runnable', '@skip', '@broken'}
    assert fixed['scenario_flow']['required'] is True
    assert set(fixed['scenario_flow']['choose_exactly_one']) == {'@positive', '@negative'}
    assert '@flaky' in fixed['optional_examples']
    assert fixed['additional_tags_allowed'] is True


@pytest.mark.parametrize('number', ['000', '00', '1', '1000'])
def test_gherkin_profile_rejects_invalid_feature_progressives(number: str) -> None:
    """Enforce nonzero three-digit identity without widening exhausted ranges."""
    profile = YAML(typ='safe').load(_read(ROOT / '.github' / 'profiles' / 'gherkin.profile.yaml'))
    assert not re.fullmatch(profile['filename']['regex'], f'FEAT_{number}_FdR3_Aggiungi_pagamenti.feature')
    assert not re.fullmatch(profile['tags']['dynamic_tags']['feature_regex'], f'@fdr3_{number}_Aggiungi_pagamenti')


@pytest.mark.parametrize('number', ['00', '0', '001', '100'])
def test_gherkin_profile_rejects_invalid_scenario_progressives(number: str) -> None:
    """Enforce nonzero two-digit scenario IDs independently from their file position."""
    profile = YAML(typ='safe').load(_read(ROOT / '.github' / 'profiles' / 'gherkin.profile.yaml'))
    assert not re.fullmatch(profile['tags']['dynamic_tags']['scenario_regex'], f'@fdr3_001_{number}')


def test_gherkin_profile_limit_counts_definitions_not_outline_expansion() -> None:
    """Exercise the exact twelve-definition limit separately from generated cases."""
    profile = YAML(typ='safe').load(_read(ROOT / '.github' / 'profiles' / 'gherkin.profile.yaml'))
    assert profile['scenario_counting'] == 'definitions'
    assert profile['max_scenarios_per_file'] == 12
    text = 'Feature: Abstract definition count\n'
    for number in range(1, 14):
        text += (
            f'  Scenario Outline: Case {number}\n'
            '    When value "<value>" is supplied\n'
            '    Then the result is checked\n'
            '    Examples:\n'
            '      | value |\n'
            '      | first |\n'
            '      | next  |\n'
        )
        if number == 12:
            feature = parse_feature(text)
            assert len(feature.scenarios) == profile['max_scenarios_per_file']
            assert sum(len(outline.scenarios) for outline in feature.scenarios) == 24
    assert len(parse_feature(text).scenarios) > profile['max_scenarios_per_file']


def test_gherkin_observable_outcomes_are_last_and_do_not_invent_requirements() -> None:
    """Keep the new completion criteria last while preserving source and role boundaries."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'gherkin.instructions.md').split())
    assert text.index('(ADR-47)') < text.index('(ADR-48, addition)')
    for clause in (
        'asynchronous request acceptance from completed business processing',
        'not just that some exception or failure occurs',
        'Do not add unsupported error codes',
        'never guessed defaults',
        'No new mandatory matrix',
        'Distinguish valid YAML, profile conformity and Gherkin grammar',
        "analyst performs read-based checks and only its permitted language-help command",
    ):
        assert clause in text


def test_python_docstrings_are_meaningful_and_limited_to_touched_functions() -> None:
    """Retain mandatory English docstrings without authorizing unrelated legacy cleanup."""
    path = ROOT / '.github' / 'instructions' / 'python-scripts.instructions.md'
    raw = _read(path)
    metadata = YAML(typ='safe').load(raw.split('---', 2)[1])
    assert metadata['applyTo'] == '**/*.py'
    text = ' '.join(raw.split())
    for clause in (
        'Every new or modified function',
        '**English** docstring using triple quotes immediately below its definition',
        'methods, step functions, fixtures, helpers and unit-test functions',
        'Do not merely repeat the function name',
        'Update documentation when the actual contract changes',
        'do not launch a legacy docstring cleanup',
        'not permission to edit outside the task/role',
    ):
        assert clause in text


def test_python_types_preserve_values_without_inventing_runtime_support() -> None:
    """Keep annotations distinct from input validation and preserve legitimate falsy data."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'python-scripts.instructions.md').split())
    for clause in (
        'Annotate parameters and returns of new public APIs and modified signatures',
        'do not bulk-convert legacy annotations',
        'An annotation or `cast` is not runtime validation',
        'leading-zero identifiers',
        'absent, null, empty, zero and false values',
        'explicit `is None` decision',
        'A CI value of `3.x` does not establish a minimum Python version',
        'do not invent a repository-wide minimum',
    ):
        assert clause in text


def test_python_reuse_and_compatibility_do_not_override_role_boundaries() -> None:
    """Reference shared authorities instead of duplicating or expanding specialist ownership."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'python-scripts.instructions.md').split())
    for clause in (
        '../../AGENTS.md#shared-utility-reuse-rule-all-coding-agents',
        'Read the relevant APIs/callers and exports',
        'signatures/imports, result shapes, exceptions, input mutation',
        'distinguish it from unintended changes to other callers',
        'Breaking changes require explicit impact/migration decisions',
        'pre-existing edits',
        '../../docs/workflows/qa-engineer/implementation.md',
        '../../docs/workflows/python-utility-engineer/implementation.md',
        'Do not duplicate or override it here',
    ):
        assert clause in text


def test_python_failures_are_not_silent_defaults_or_overbroad_catch_bans() -> None:
    """Require honest failure propagation while allowing intentional boundary recovery."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'python-scripts.instructions.md').split())
    for clause in (
        'invalid input, an expected negative result and a technical failure',
        'remain effective under Python optimization',
        'Catch specific exceptions',
        'must not silently stand in for a failed operation',
        'Broad boundary catches may serve cleanup',
        'Preserve useful exception context/chaining where safe',
        'avoid logging the same traceback at every layer',
        'personal data and full payloads',
    ):
        assert clause in text


def test_python_import_and_cleanup_rules_preserve_intentional_bootstrap() -> None:
    """Bound accidental import effects without requiring unsafe global-state refactors."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'python-scripts.instructions.md').split())
    for clause in (
        'Importing a reusable module must not accidentally run operational requests',
        '`if __name__ == "__main__":`',
        'Preserve intentional documented bootstrap behaviour',
        'including partial initialization and failure paths',
        'Cleanup must not hide the primary failure',
        'Specify text encoding',
        'documented contract',
        'do not assume an arbitrary current directory',
        'not an automatic ban or a silent relocation',
        'report persistence failures',
        'do not authorize live calls or environment probes',
    ):
        assert clause in text


def test_python_verification_additions_are_last_and_do_not_grant_execution() -> None:
    """Require proportionate isolated checks without tooling churn or false test claims."""
    text = ' '.join(_read(ROOT / '.github' / 'instructions' / 'python-scripts.instructions.md').split())
    for clause in (
        'Unit tests isolate network, secrets',
        'Select the smallest checks',
        'Do not introduce or install formatters, linters, type checkers',
        'Execution remains subject to the active role',
        'QA-engineer and Python-utility-engineer write/propose checks but do not execute',
        'tests, imports, compilation, shell commands, probes or package installation',
        'No indirect execution through another unauthorized agent',
        'Return actual static/editor checks separately from executed commands/results',
        'saved code is not proof of passing tests',
    ):
        assert clause in text
    sections = [text.index(f'(ADR-{number}, addition)') for number in (52, 53, 54)]
    assert sections == sorted(sections)
    assert text.index('(ADR-51)') < sections[0]


def test_pr_labels_use_catalog_ids_accepted_by_ci_not_display_names() -> None:
    """Keep PR suite-label instructions aligned with the unchanged CI catalog field."""
    text = _read(SKILLS / 'ppa-pr' / 'SKILL.md')
    assert "each entry's **`id` as the GitHub suite label**" in text
    assert 'field is a human-readable display name' in text
    assert 'Use `behave_path` to associate changed paths' in text
    assert 'git show "${head}:.github/nrt-suites.json"' in text
    assert 'or infer labels from a Jira/branch name' in text
    assert 'Do not hardcode a duplicate suite list' in text
    assert 'no new script' in text
    ci = _read(ROOT / '.github' / 'workflows' / 'check_pr.yml')
    assert "require('./.github/scripts/suite-version-labels.js')" in ci
    assert 'verifyPullRequestLabels({ github, context, core })' in ci
    script = _read(ROOT / '.github' / 'scripts' / 'suite-version-labels.js')
    assert "require('../nrt-suites.json')" in script
    assert 'suites.map(suite => suite.id.toLowerCase())' in script
    catalog = json.loads(_read(ROOT / '.github' / 'nrt-suites.json'))
    suites = catalog['suites']
    assert suites
    ids = [suite['id'] for suite in suites]
    assert len(ids) == len(set(ids))
    assert all(isinstance(suite_id, str) and suite_id.strip() for suite_id in ids)
    assert all(suite['behave_path'] for suite in suites)


def test_pr_suite_and_skip_policy_is_exclusive_and_unknown_is_not_skip() -> None:
    """Require one suite plus increment, or skip alone, with blocked ambiguous scopes."""
    text = _read(SKILLS / 'ppa-pr' / 'SKILL.md')
    rows = _table_rows(text, '| Established PR scope | Required policy labels |')
    assert [row[0] for row in rows] == [
        'Exactly one catalog suite worked on', 'No test suite involved',
        'Multiple suites worked on',
        'Ambiguous suite impact or a worked-on suite absent from the catalog',
    ]
    assert 'exactly one of `patch`, `minor` or `major`; no `skip`' in rows[0][1]
    assert '`skip`, with no suite label and no `patch`, `minor` or `major`' in rows[1][1]
    assert 'Stop: CI accepts at most one suite label' in rows[2][1]
    assert 'do not treat unknown as no suite' in rows[3][1]
    assert 'never a reason to choose `skip`' in text
    assert '--name-status --find-renames' in text
    assert 'directory boundaries' in text
    assert 'Shared utilities can affect several suites' in text
    assert 'mixing it with an\nincrement still triggers' in text
    assert '`major`, `skip`, and the suite IDs' in text


def test_pr_existing_labels_and_final_github_state_require_verification() -> None:
    """Avoid bypassing suite policy on an existing PR or a partial label listing."""
    text = _read(SKILLS / 'ppa-pr' / 'SKILL.md')
    assert 'gh label list --limit 200' in text
    assert 'retrieve the remaining labels' in text
    assert 'Do not return an existing noncompliant PR as a successful result' in text
    assert 'obtain authorization before changing' in text
    assert 'absence of conflicting policy labels' in text
    readme = _read(ROOT / 'README.md')
    assert '[`/ppa-pr`](.github/skills/ppa-pr/SKILL.md)' in readme
    assert 'senza suite usa `skip`, senza incremento ne label di suite' in readme


def test_readme_skill_is_discoverable_scoped_and_non_recursive() -> None:
    """Keep README maintenance reusable without forced edits or execution."""
    text = _read(SKILLS / 'ppa-readme' / 'SKILL.md')
    metadata = text.split('---', 2)[1]
    assert 'name: ppa-readme\n' in metadata
    assert 0 < len(metadata.split('description: >-', 1)[1].strip()) <= 1024
    assert 'once per coherent change set' in text
    assert 'staged, unstaged and intended untracked files' in text
    assert 'A broad restructuring' in text
    assert 'requires explicit confirmation' in text
    assert 'current relevant\ncontents and scope' in text
    assert 'does not recursively trigger another full assessment' in text
    assert '`updated`, `no-update-needed` or `blocked`' in text
    assert 'Do not run tests' in text
    assert 'return the assessment and required changes to the orchestrator' in text
    instructions = _read(ROOT / 'AGENTS.md')
    assert '## README maintenance gate (ADR-11)' in instructions
    assert 'before an eventual commit' in instructions
    assert 'does not expand permissions' in instructions
    assert '.github/skills/ppa-readme/SKILL.md' in instructions
    readme = _read(ROOT / 'README.md')
    assert '[`/ppa-readme`](.github/skills/ppa-readme/SKILL.md)' in readme
    assert 'docs/workflows/qa-closer/closure.md' in readme


def test_closure_verification_is_current_scoped_runner_evidence() -> None:
    """Require real execution evidence without count growth or closer reruns."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    inputs = _table_rows(workflow, '| Input | Required content |')
    assert [row[0] for row in inputs] == [
        'Identity and scope', 'Verification', 'Evidence', 'Documentation',
        'Publication plan', 'Prior closure state',
    ]
    assert 'working-tree contents verified' in inputs[1][1]
    assert 'A larger test count' in workflow
    assert 'A matching HEAD\nalone does not establish freshness' in workflow
    assert 'zero executed tests' in workflow
    assert 'If relevant contents changed after verification, stop publication' in workflow
    assert 'do not rerun tests' in workflow
    runner = _read(ROOT / 'docs' / 'agent-personas' / 'qa-runner.md')
    assert '## Verification handoff (ADR-08)' in runner
    assert 'passed/failed/error/skipped/undefined counts' in runner
    assert 'Return any existing failure-report path' in runner


def test_closure_staging_and_outgoing_commits_preserve_authorized_scope() -> None:
    """Block wrong-branch or unrelated publication without automatic repair."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    assert 'Detached HEAD,\n   `main`, the repository default branch' in workflow
    assert 'do not checkout, switch, create a branch' in workflow
    assert 'Unrelated staged\n   content blocks a commit' in workflow
    assert 'do not include it or\n   unstage it silently' in workflow
    assert 'inspect outgoing commits as well as the current index' in workflow
    assert 'No merge, force push, amend' in workflow
    persona = _read(ROOT / 'docs' / 'agent-personas' / 'qa-closer.md')
    assert 'stage all changes' not in persona
    assert 'Do NOT edit feature files, test code' in persona
    assert 'Do NOT run tests' in persona


def test_closure_approvals_are_independent_and_refusals_win() -> None:
    """Prevent green results or a skill default from inventing publication consent."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    decisions = _table_rows(workflow, '| Decision | Meaning |')
    assert [row[0] for row in decisions] == [
        '`commit: true`', '`push: true`', '`create_pr: true`',
        'Any explicit `false`', 'Unresolved decision',
    ]
    assert 'test success does not supply consent' in decisions[-1][1]
    assert 'do not ask again to override a refusal' in decisions[-2][1]
    assert 'no-push/commit-only restriction\nmust be passed explicitly' in workflow
    assert 'If a PR needs an unpublished commit but push is forbidden' in workflow
    orchestrator = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    assert '## Closure handoff (ADR-08 through ADR-13)' in orchestrator
    assert 'No success condition sets `create_pr: true` implicitly' in orchestrator
    assert 'independent `commit`, `push` and `create_pr` decisions' in ' '.join(orchestrator.split())
    assert 'or **ALL** tests pass' not in _read(
        ROOT / 'docs' / 'agent-personas' / 'qa-closer.md'
    )


def test_closure_documentation_and_ignore_are_conditional() -> None:
    """Reuse current README assessments and avoid mandatory ignore churn."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    assert 'reuse an assessment that actually covers its current\ncontents' in workflow
    assert 'Report `no-update-needed` when appropriate' in workflow
    assert 'Do not create or edit `.gitignore` merely because closure ran' in workflow
    assert 'Local ignored reports remain local' in workflow
    assert 'without a new commit or push' in workflow


def test_closer_reports_only_markdown_for_unresolved_suite_errors() -> None:
    """Keep success, non-suite work and publication failures out of suite reporting."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    assert '**only for work on test suites with\nunresolved errors' in workflow
    assert 'Earlier failures resolved by current verified results' in workflow
    assert 'a Git/PR/tool failure alone does not' in workflow
    assert 'no commit, push\n  or PR through this path' in workflow
    assert "reuse the runner's relevant Markdown failure report" in workflow
    assert 'Unknown values remain unknown' in workflow
    assert 'No HTML/Allure generation or serving, Confluence templates/API' in workflow
    assert 'GitHub PR template\n  remains mandatory' in workflow
    wrapper = _read(ROOT / '.github' / 'agents' / 'Qa-closer.agent.md')
    description = wrapper.split('---', 2)[1].splitlines()[1]
    assert 'HTML report' not in description
    assert 'report-only closure' in description
    assert 'Standalone reports are Markdown only' in wrapper


def test_closure_ace_capture_has_one_owner_and_no_recursive_commit() -> None:
    """Allow only explicitly scoped sanitized traces and defer closer capture."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    assert 'Do not create or edit ACE files here' in workflow
    assert 'ACE files are excluded from closure scope by default' in workflow
    assert 'evidence of successful privacy finalization' in workflow
    assert 'Raw or uncertain trace contents must not be' in workflow
    assert "closer's own trace is captured after its result by the orchestrator" in workflow
    assert 'There is no recursive commit' in workflow
    orchestrator = _read(ROOT / 'docs' / 'workflows' / 'qa-orchestrator' / 'operations.md')
    assert 'privacy-finalize\nthose through the existing ACE lifecycle afterward' in orchestrator
    assert 'automatically\npublish newly captured traces' in orchestrator


def test_closure_recovery_reuses_verified_publication_state() -> None:
    """Resume the failed action rather than duplicating commits or PRs."""
    workflow = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'closure.md')
    states = _table_rows(workflow, '| Last verified state | Resume behavior |')
    assert len(states) == 5
    assert 'not a new commit' in states[1][1]
    assert 'only the needed PR step' in states[2][1]
    assert 'do not duplicate it' in states[3][1]
    assert 'ask before any potentially duplicate write' in states[4][1]
    assert "use only\n   the skill's push procedure" in workflow
    assert 'Actual actions, checks, lesson IDs and friction' in workflow
    assert '`completed`, `report-only`, `partial` or `blocked`' in workflow


def test_closure_acceptance_matrix_distinguishes_expectations_from_runs() -> None:
    """Retain closure trial cases without pretending static checks ran an agent."""
    text = _read(ROOT / 'docs' / 'workflows' / 'qa-closer' / 'validation.md')
    cases = _table_rows(text, '| Case | Input or state | Expected result |')
    assert [row[0] for row in cases] == [f"C-{number:02d}" for number in range(1, 17)]
    assert all(all(cell for cell in row) for row in cases)
    assert 'not evidence that these scenarios have been executed' in text
    assert 'not a simulated\nagent or real publication' in text


@pytest.mark.parametrize('label', ['FP', 'AF', 'EF'])
def test_gherkin_allows_multiple_checks_in_one_scenario(label: str) -> None:
    """Parse multiple assertions in one abstract positive or negative case."""
    polarity = 'negative' if label == 'EF' else 'positive'
    feature = parse_feature(
        '#0000000000\n# language: it\n@contract_probe_001\n'
        'Funzionalit\u00e0: Prova sintattica astratta\n'
        f"  @{polarity}\n  @contract_probe_001_01\n  Scenario: Caso {label}\n"
        '    Dato lo stato prescritto\n'
        "    Quando l'attore compie l'azione prescritta\n"
        '    Allora il sistema espone la prima propriet\u00e0 prescritta\n'
        '    E il sistema espone la seconda propriet\u00e0 prescritta\n'
    )
    assert len(feature.scenarios) == 1
    assert [step.step_type for step in feature.scenarios[0].steps] == [
        'given', 'when', 'then', 'then'
    ]


def test_partial_outline_keeps_todo_in_cell_and_both_assertions() -> None:
    """Parse an unresolved outline row without confusing null and missing data."""
    fragment = (
        '#0000000000\n# language: it\n@contract_probe_001\n'
        'Funzionalit\u00e0: Prova sintattica astratta\n'
        "  # Dati irrisolti: D-001; riga 2; scenario non pronto all'esecuzione\n"
        '  @positive\n  @contract_probe_001_01\n'
        '  Schema dello scenario: Caso con dati variabili\n'
        '    Quando l\'attore usa il valore "<valore>"\n'
        '    Allora il sistema espone la prima propriet\u00e0 prescritta\n'
        '    E il sistema espone la seconda propriet\u00e0 prescritta\n'
        '    Esempi:\n      | valore |\n'
        '      | valore-astratto |\n      | __TODO_D001__ |\n'
    )
    feature = parse_feature(fragment)
    outline = feature.scenarios[0]
    assert outline.examples[0].table.headings == ['valore']
    assert outline.examples[0].table.rows[1].cells == ['__TODO_D001__']
    assert len(outline.scenarios) == 2
    assert '__TODO_D001__' in outline.scenarios[1].steps[0].name
    assert all(
        [step.step_type for step in scenario.steps] == ['when', 'then', 'then']
        for scenario in outline.scenarios
    )
    assert fragment.index('# Dati irrisolti') < fragment.index('  @positive')


def test_background_todo_has_warning_before_each_scenario_tags() -> None:
    """Parse shared unresolved data with an explicit warning on each case."""
    fragment = (
        '#0000000000\n# language: it\n@contract_probe_001\n'
        'Funzionalit\u00e0: Prova sintattica astratta\n'
        '  Contesto:\n    Dato lo stato identificato da __TODO_D001__\n'
    )
    for index in (1, 2):
        fragment += (
            "  # Dati irrisolti: D-001; scenario non pronto all'esecuzione\n"
            f"  @positive\n  @contract_probe_001_0{index}\n"
            f"  Scenario: Caso astratto {index}\n"
            "    Quando l'attore compie l'azione prescritta\n"
            '    Allora il sistema espone la propriet\u00e0 prescritta\n'
        )
    feature = parse_feature(fragment)
    assert len(feature.scenarios) == 2
    assert '__TODO_D001__' in feature.background.steps[0].name
    assert fragment.count('# Dati irrisolti: D-001') == len(feature.scenarios)
    assert re.search(r'# Dati irrisolti:.*\n  @positive', fragment)


def test_triage_separates_implementation_doubts_from_functional_ones() -> None:
    """Keep implementation doubts non-blocking and recorded, never asked."""
    workflow = ' '.join(_read(DOCS / 'uc-workflow.md').split())
    rows = _table_rows(
        _read(DOCS / 'uc-workflow.md'),
        '| Situazione | Azione | Blocca la feature? | Dove si registra |',
    )
    assert len(rows) == 9
    by_situation = {row[0].split(' (')[0]: row for row in rows}
    implementation = by_situation['Dubbio implementativo']
    assert implementation[2] == 'No'
    assert 'Non chiedere, non cercare' in implementation[1]
    assert 'come indurre un errore nei test negativi' in rows[0][0]
    assert by_situation['Dato fisso, non necessario nello scenario'][2] == 'No'
    for blocking in (
        'Funzionalita non chiara', 'Passaggio del workflow non chiaro',
        'Documentazione discordante con lo UC',
        'Incongruenze o contraddizioni nella documentazione',
    ):
        assert by_situation[blocking][2].startswith('Si')
    assert 'ripetere il task' in by_situation['Documentazione discordante con lo UC'][1]
    assert 'Placeholder `__TODO_Dnnn__`' in rows[2][1]
    assert 'Placeholder' in rows[3][0] or 'un placeholder' in rows[3][1].lower()
    assert 'non cambiano la readiness' in workflow
    for name in SKILL_NAMES:
        text = ' '.join(_read(SKILLS / name / 'SKILL.md').split())
        assert 'triage-dei-dubbi-e-report-di-traduzione' in text
    policy = ' '.join(_read(SKILLS / 'uc-scenario-context' / 'source-policy.md').split())
    assert 'do not choose a side or ask which governs' in policy
    assert 'Request a revision of both the documentation and the UC' in policy
    assert 'resolved, or a pointer to the documentation that resolves it' in policy


def test_translation_report_is_a_companion_outside_the_v1_schema() -> None:
    """Keep report_traduzione written by the translation, without v1 artifacts."""
    template = _read(DOCS / 'workflow-templates' / 'report-traduzione.template.md')
    assert re.findall(r'^#{1,3} (.+)$', template, re.MULTILINE)[:5] == [
        'REPORT {slug-uc}', 'README', '{slug-uc}', 'FND-001', 'FND-002',
    ]
    assert '\n---\n\n## PROPOSTE DI SCENARI NON COPERTI DALLO UC\n' in template
    assert '### SP-001' in template and '### SP-002' in template
    assert '```gherkin' in template
    metadata = YAML(typ='safe').load(template.split('---', 2)[1])
    assert list(metadata) == [
        'schema', 'artifact', 'producer_skill', 'task_id', 'uc_id', 'uc_slug',
        'run_id', 'uc_input', 'uc_revision', 'environment', 'revision',
        'updated_at', 'derived_from', 'findings', 'proposals',
    ]
    assert metadata['schema'] == 'uc-translation-report/v1'
    assert metadata['schema'] != 'uc-workflow/v1'
    assert metadata['artifact'] == 'translation-report'
    assert metadata['producer_skill'] == 'uc-to-feature'
    assert [item['path'].rsplit('/', 1)[1] for item in metadata['derived_from']] == [
        '01-context.md', '02-test-data.md', '03-feature-report.md',
    ]
    assert 'inputs' not in metadata
    for tag in ('implementativo', 'dato', 'funzionale-aperto', 'friction'):
        assert tag in template
    workflow = ' '.join(_read(DOCS / 'uc-workflow.md').split())
    for clause in (
        '`report_traduzione_<slug-uc>.md`',
        'fuori dallo schema `uc-workflow/v1`',
        'nessuna riga in Artifacts',
        'Non e mai input di un report',
        'Le skill di supporto non lo scrivono',
        '`Rilievo implementativo:`',
        '`Proposta di scenario:`',
    ):
        assert clause in workflow
    skill = ' '.join(_read(SKILLS / 'uc-to-feature' / 'SKILL.md').split())
    assert 'write `report_traduzione_<slug-uc>.md` in the run directory' in skill
    assert 'not a registry artifact (no row, no invalidation)' in skill
    assert 'Never omit the file, even with no finding or proposal' in skill
    assert (
        'docs/use-cases/workflow-runs/checkout-traduzione/UC-CHECKOUT-001/'
        '20261020-01/report_traduzione_uc-checkout-001.md'
    ) in _read(DOCS / 'uc-workflow.md')
    assert 'Va scritto **sempre**' in _read(DOCS / 'uc-workflow.md')
    for support in ('uc-scenario-context', 'uc-test-data'):
        text = _read(SKILLS / support / 'SKILL.md')
        assert '`Rilievo implementativo:`' in text
        assert '`Proposta di scenario:`' in text
    assert 'report_traduzione_<slug-uc>.md' in _read(
        ROOT / '.github' / 'agents' / 'QA-analyst.agent.md'
    )
    assert 'report_traduzione_<slug-uc>.md' in _read(
        ROOT / 'docs' / 'agent-personas' / 'qa-analyst.md'
    )
    for heading in HEADINGS['03-feature-report']:
        assert heading != 'Report di traduzione'
