"""Pre-ERRL checks. Only fully verified rules receive pass."""
from collections import Counter
RULES = {g: n for g, n in [('P', 2), ('E', 3), ('A', 2), ('D', 6), ('C', 2), ('I', 3), ('R', 3), ('CP', 6), ('REC', 12)]}

def validate(cp: dict) -> list[dict]:
    """Evaluate stored-record checks; unresolved requirements remain unavailable."""
    results = {f'CV-{g}{i:02}': {'rule_id': f'CV-{g}{i:02}', 'status': 'unavailable', 'message': 'Requires additional verification', 'automated_checks': []} for g, n in RULES.items() for i in range(1, n + 1)}

    def check(rule, ok, ids, message):
        results['CV-' + rule]['automated_checks'].append({'status': 'pass' if ok else 'fail', 'record_ids': ids, 'message': message})
    kinds = {'participant': 'participants', 'decision': 'decisions', 'contribution': 'contributions', 'interaction': 'interactions', 'evidence': 'evidence', 'reconciliation': 'reconciliations'}
    idx = {k: {r[k + '_id']: r for r in cp[v]} for k, v in kinds.items()}
    for k, v in kinds.items():
        rule = {'participant': 'P01', 'decision': 'D01', 'contribution': 'C01', 'interaction': 'I01', 'evidence': 'E01', 'reconciliation': 'REC01'}[k]
        check(rule, len(idx[k]) == len(cp[v]), [], f'Unique {k} IDs')

    def refs(rule, kind, values, rid):
        check(rule, all((v in idx[kind] for v in values)), [rid], f'{kind} references resolve')

    def opt(v):
        return [] if v is None else [v]
    for e in cp['evidence']:
        rid = e['evidence_id']
        refs('E01', 'participant', e['source_participant_ids'], rid)
        refs('P01', 'participant', e['source_participant_ids'], rid)
        check('E01', e['session_id'] in cp['coverage']['session_ids'], [rid], 'Evidence session covered')
        check('CP03', e['session_id'] in cp['coverage']['session_ids'], [rid], 'Evidence session covered')
    refs('CP03', 'participant', cp['review']['reviewed_by'], cp['checkpoint_id'])
    refs('P01', 'participant', cp['review']['reviewed_by'], cp['checkpoint_id'])
    incoming = set()
    for d in cp['decisions']:
        rid = d['decision_id']
        refs('D01', 'contribution', d['contribution_ids'] + opt(d['origin_contribution_id']), rid)
        refs('D01', 'evidence', d['evidence_refs'], rid)
        pairs = [(r['decision_id'], r['relationship_type']) for r in d['related_decisions']]
        refs('D02', 'decision', [p[0] for p in pairs], rid)
        refs('D01', 'decision', [p[0] for p in pairs], rid)
        check('D02', len(set(pairs)) == len(pairs) and all((p[0] != rid for p in pairs)), [rid], 'No duplicate or self relationships')
        incoming.update((p[0] for p in pairs if p[1] == 'supersedes'))
        h = d['status_history']
        check('D03', h[0]['previous_status'] is None and h[-1]['new_status'] == d['status'] and all((a['new_status'] == b['previous_status'] for a, b in zip(h, h[1:]))), [rid], 'Status chain')
        for s in h:
            refs('P01', 'participant', opt(s['actor_id']), rid)
            refs('D01', 'evidence', s['evidence_refs'], rid)
            if s['new_status'] == 'adopted':
                refs('D04', 'participant', opt(s['actor_id']), rid)
                refs('D04', 'evidence', s['evidence_refs'], rid)
        origin = d['origin_contribution_id']
        if origin in idx['contribution']:
            a, b = (d['origin_attribution'], idx['contribution'][origin]['attribution'])
            check('D06', a['kind'] == b['kind'] and all((set(a[k]) == set(b[k]) for k in ('participant_ids', 'candidate_ids'))), [rid, origin], 'Origin attribution matches')
        for cid in d['contribution_ids']:
            check('C01', cid in idx['contribution'] and rid in idx['contribution'][cid]['decision_ids'], [rid, cid], 'Reciprocal link')
    for d in cp['decisions']:
        check('D02', d['status'] != 'superseded' or d['decision_id'] in incoming, [d['decision_id']], 'Superseded has incoming supersedes')
    for c in cp['contributions']:
        rid = c['contribution_id']
        refs('C01', 'decision', c['decision_ids'], rid)
        refs('C01', 'evidence', c['evidence_refs'], rid)
        for did in c['decision_ids']:
            check('C01', did in idx['decision'] and rid in idx['decision'][did]['contribution_ids'], [rid, did], 'Reciprocal link')
    for kind, field in [('decision', 'origin_attribution'), ('contribution', 'attribution')]:
        for r in cp[kinds[kind]]:
            for rule in ('P01', 'A01'):
                refs(rule, 'participant', r[field]['participant_ids'] + r[field]['candidate_ids'], r[kind + '_id'])
    for i in cp['interactions']:
        rid = i['interaction_id']
        refs('I01', i['target_kind'], [i['target_id']], rid)
        refs('I01', 'participant', [i['actor_id']] + i['target_participant_ids'], rid)
        refs('P01', 'participant', [i['actor_id']] + i['target_participant_ids'], rid)
        refs('I01', 'evidence', i['evidence_refs'], rid)
        refs('I01', 'contribution', opt(i['linked_contribution_id']), rid)
        c = idx['contribution'].get(i['linked_contribution_id'])
        if c and c['attribution']['participant_ids']:
            check('I02', i['actor_id'] in c['attribution']['participant_ids'], [rid], 'Confirmed attribution includes actor')
    revs = []
    for k, v in kinds.items():
        for r in cp[v]:
            for rev in r['revision_history']:
                rid = rev['revision_id']
                revs.append(rid)
                a, b = (rev['prior_values'], rev['new_values'])
                check('R01', a.keys() == b.keys() and a != b, [rid], 'Changed keys and values')
                refs('R03', 'participant', opt(rev['actor_id']), rid)
                refs('P01', 'participant', opt(rev['actor_id']), rid)
                refs('R03', 'evidence', rev['evidence_refs'], rid)
    check('R01', len(revs) == len(set(revs)), [], 'Unique revision IDs')
    check('CP01', cp['checkpoint_id'] != cp['previous_checkpoint_id'], [cp['checkpoint_id']], 'Not own predecessor')
    for r in cp['reconciliations']:
        rid = r['reconciliation_id']
        k = r['record_kind']
        ids = [r['source_record_id'], r['canonical_record_id']]
        refs('REC02', k, ids, rid)
        refs('REC03', k, ids, rid)
        check('REC04', ids[0] != ids[1], [rid], 'Distinct endpoints')
        refs('REC07', 'evidence', r['evidence_refs'], rid)
        refs('REC08', 'participant', [r['actor_id']], rid)
        refs('P01', 'participant', [r['actor_id']], rid)
        for rev in r['revision_history']:
            if rev['new_values'].get('status') in ('approved', 'rejected', 'revoked'):
                actor = idx['participant'].get(rev['actor_id'])
                check('REC08', bool(actor and actor['participant_type'] == 'human' and rev['evidence_refs']), [rid, rev['revision_id']], 'Lifecycle human actor and evidence present')
    complete = {'P01', 'E01', 'D01', 'D02', 'D03', 'C01', 'I01', 'R01', 'CP03', 'REC01', 'REC02', 'REC03', 'REC04', 'REC07'}
    for key, r in results.items():
        rule = key[3:]
        checks = r['automated_checks']
        if any((c['status'] == 'fail' for c in checks)):
            r.update(status='fail', message='At least one automated check failed')
        elif rule in complete and all((len(idx[k]) == len(cp[v]) for k, v in kinds.items())):
            r.update(status='pass', message='Stored-record checks passed')
        elif rule == 'D06':
            origins = [d['origin_contribution_id'] for d in cp['decisions'] if d['origin_contribution_id'] is not None]
            if not origins:
                r.update(status='not_applicable', message='No origin contribution references')
            elif all((o in idx['contribution'] for o in origins)) and len(idx['contribution']) == len(cp['contributions']) and len(idx['decision']) == len(cp['decisions']):
                r.update(status='pass', message='Stored snapshot origin attribution matches')
        elif rule in {'A01', 'REC05', 'REC06', 'REC10', 'C02'}:
            r['message'] = 'Requires AN02 effective-record checks; semantic review where applicable'
        elif rule in {'R02', 'CP01', 'CP05', 'REC09'}:
            r['message'] = 'Requires prior snapshots or review evidence'
    return list(results.values())
