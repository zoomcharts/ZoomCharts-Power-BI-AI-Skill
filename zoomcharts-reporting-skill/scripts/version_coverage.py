"""Describe saved visual-version evidence without inferring the running version."""
import re


def saved_versions(visual):
    versions = set()
    unresolved = False
    entries = visual.get('objects', {}).get('license', [])
    for entry in entries:
        if entry.get('selector'):
            continue
        properties = entry.get('properties', {})
        if 'lastVersionUsed' not in properties:
            continue
        expression = properties['lastVersionUsed']
        raw = expression.get('expr', {}).get('Literal', {}).get('Value') if isinstance(expression, dict) else None
        match = re.fullmatch(r"'v?(\d+\.\d+\.\d+\.\d+)'", raw) if isinstance(raw, str) else None
        if match:
            versions.add(match[1])
        else:
            unresolved = True
    return sorted(versions), unresolved


def coverage(visual, cap):
    versions, unresolved = saved_versions(visual)
    snapshot = cap.get('sourcePackageVersion')
    if len(versions) > 1:
        status = 'conflicting_saved_markers'
    elif unresolved or not versions or not snapshot:
        status = 'unknown'
    elif versions[0] == snapshot:
        status = 'matches_saved_marker'
    else:
        status = 'different_saved_marker'
    return {
        'snapshotVersion': snapshot,
        'savedVersionMarkers': versions,
        'unresolvedSavedMarker': unresolved,
        'status': status,
        'evidenceSource': 'unselected license.lastVersionUsed literal in saved visual',
        'runtimeVersionVerified': False,
    }


def notice(record):
    return ('Visual-version coverage: snapshot ' + str(record['snapshotVersion'] or 'unknown') +
            '; saved marker(s) ' + (', '.join(record['savedVersionMarkers']) or 'unknown') +
            '; ' + record['status'] + '. Familiar reference checks continue; version-dependent '
            'conflicts need matching metadata. Saved markers do not prove the current runtime version.')
