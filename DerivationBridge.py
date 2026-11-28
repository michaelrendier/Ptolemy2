"""
DerivationBridge — ValaQuenta adapter for Ptolemy2.

Thin layer between the Philadelphos command interface and the engine.
No GUI. Pure engine output to PtolOut.

Command prefix in Ptolemy2: ~
    ~ <text>                — process text through the engine
    ~ domain <description>  — set a semantic domain (constrains the instruments)
    ~ clear                 — clear the domain (all instruments available)
    ~ faces <text>          — show all known surface forms at this prime
    ~ corpus <path>         — process a text file or directory into the lexicon
    ~ parallel <p1> | <p2>  — process parallel texts (same content, two languages)
    ~ lexicon               — show lexicon statistics
    ~ help                  — this message

Knowledge  = the prime (γ, E) — the mathematical fact, pre-existing
Experience = the lexicon      — accumulates with every corpus processed
Wisdom     = the DC           — what the Capacitor holds after integration
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ValaQuenta import Understand, SemanticDomain, RIEMANN_ZEROS, Lexicon, CorpusProcessor

_LEXICON_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    'ValaQuenta', 'data', 'lexicon.json'
)


class DerivationBridge:
    """
    The ValaQuenta, interfaced to Ptolemy2's command output.

    Persistent lexicon: loads from disk on startup, saves after every corpus run.
    Knowledge + Experience = Wisdom.
    """

    def __init__(self):
        self.engine   = Understand(tau=1.0)
        self._domain  = None
        self.lexicon  = Lexicon(path=_LEXICON_PATH)
        self.corpus   = CorpusProcessor(
            engine=self.engine,
            lexicon=self.lexicon,
            save_every=500,
        )

    # ── public command handlers ────────────────────────────────────────────────

    def process(self, text: str) -> str:
        """
        Process a surface form. Find its prime. Record the face.
        """
        self.engine.reset_context()
        if self._domain:
            self.engine.tune(self._domain)
        word = self.engine.process(text.strip(), domain=self._domain)
        self._record(word.gamma, word.surface)
        return self._format(word)

    def set_domain(self, description: str) -> str:
        """
        Describe a semantic domain. Constrains which instruments are available.
        The description says where meaning starts and where it stops.
        """
        self._domain = self.engine.describe(description.strip())
        instruments  = self._domain.instruments(RIEMANN_ZEROS)
        T_H          = self._domain.hawking_temperature()
        tau          = self._domain.coherence_time(RIEMANN_ZEROS)
        collapsed    = self._domain.is_collapsed(RIEMANN_ZEROS)

        lines = [
            f'── Semantic Domain ───────────────────────',
            f'Description:  {description.strip()!r}',
            f'γ range:      [{self._domain.gamma_min:.4f}, {self._domain.gamma_max:.4f}]',
            f'Instruments:  {len(instruments)}  →  {[f"{z:.3f}" for z in instruments]}',
            f'T_Hawking:    {T_H:.5f}',
            f'τ (coherence): {tau:.1f}',
            f'Collapsed:    {collapsed}',
        ]
        if collapsed:
            lines.append('⚠  Neural black hole — domain has collapsed.')
            lines.append('   Only one mode available. Re-describe with a broader context.')
        lines.append('─────────────────────────────────────────')
        return '\n'.join(lines)

    def clear_domain(self) -> str:
        """Clear the domain. All Riemann zeros available again."""
        self._domain = None
        self.engine  = Understand(tau=1.0)
        return f'Domain cleared. {len(RIEMANN_ZEROS)} instruments available.'

    def faces(self, text: str) -> str:
        """
        Show all known surface forms that map to the same prime as this text.
        This is the accumulated experience — all the ways this prime has been said.
        """
        self.engine.reset_context()
        word  = self.engine.process(text.strip(), domain=self._domain)
        gamma = word.gamma
        idx   = self._zero_index(gamma)
        domain_desc = self._domain.description if self._domain else None
        known = self.lexicon.faces(gamma, domain=domain_desc, n=20)

        lines = [
            f'── Faces of γ{idx+1} = {gamma:.6f} ──────────────',
            f'Prime:   σ=0.5 + {gamma:.6f}j',
        ]
        if known:
            lines.append(f'Faces ({len(known)}):')
            for surface, count in known:
                lines.append(f'  {surface!r:<30} ({count} observations)')
        else:
            lines.append(f'Faces: 1  [{word.surface!r}]  (lexicon empty — process a corpus to build experience)')
        lines += [
            '',
            'These are all the coordinate systems pointing at this prime.',
            'The prime preexists every surface form invented to say it.',
            '─────────────────────────────────────────',
        ]
        return '\n'.join(lines)

    def help(self) -> str:
        s = self.lexicon.stats()
        lines = [
            '── ValaQuenta ──────────────────────',
            '~ <text>                  process text → prime',
            '~ domain <description>    set semantic domain',
            '~ clear                   clear domain',
            '~ faces <text>            show known faces of this prime',
            '~ corpus <path>           process file or directory → lexicon',
            '~ parallel <p1> | <p2>   align parallel texts (same content, N languages)',
            '~ lexicon                 show lexicon statistics',
            '~ help                    this message',
            '',
            f'Lexicon: {s["unique_primes"]} primes  {s["unique_faces"]} faces  {s["total_tokens"]:,} tokens  {s["files_seen"]} files',
            '',
            'Knowledge + Experience = Wisdom',
            'The prime preexists every surface form invented to say it.',
            '─────────────────────────────────────────',
        ]
        return '\n'.join(lines)

    # ── internal ───────────────────────────────────────────────────────────────

    def show_lexicon(self) -> str:
        s = self.lexicon.stats()
        lines = [
            '── Lexicon ───────────────────────────────',
            f'Unique primes:   {s["unique_primes"]}',
            f'Unique faces:    {s["unique_faces"]}',
            f'Total tokens:    {s["total_tokens"]:,}',
            f'Files processed: {s["files_seen"]}',
            f'Domains indexed: {s["domains_indexed"]}',
            f'Saved at:        {_LEXICON_PATH}',
        ]
        if s['unique_primes'] > 0:
            lines.append('')
            lines.append('Most populated primes:')
            for gamma in sorted(self.lexicon.known_gammas())[:10]:
                top = self.lexicon.faces(gamma, n=3)
                faces_str = ', '.join(f'{s!r}({c})' for s, c in top)
                lines.append(f'  γ={gamma:.6f}  {faces_str}')
        lines.append('─────────────────────────────────────────')
        return '\n'.join(lines)

    def process_corpus(self, cmd: str) -> str:
        """
        ~ corpus <path>  — process a file or directory
        """
        path = cmd.strip()
        if not os.path.exists(path):
            return f'Path not found: {path!r}'

        lines = [f'── Corpus: {path} ──────────────────────']
        if os.path.isfile(path):
            result = self.corpus.process_file(path, verbose=False)
            if result.get('skipped'):
                lines.append('Already processed — skipped.')
            elif result.get('error'):
                lines.append(f'Error: {result["error"]}')
            else:
                lines.append(f'Passages: {result["passages"]}')
                lines.append(f'Words:    {result["words"]:,}')
                lines.append(f'Time:     {result["time_s"]:.2f}s')
        else:
            result = self.corpus.process_directory(path, verbose=False)
            lines.append(f'Files:    {result.get("files", 0)}')
            lines.append(f'Passages: {result.get("passages", 0):,}')
            lines.append(f'Words:    {result.get("words", 0):,}')
            lines.append(f'Time:     {result.get("time_s", 0):.2f}s' if 'time_s' in result else '')

        self.lexicon.save()
        lines.append('')
        s = self.lexicon.stats()
        lines.append(f'Lexicon now: {s["unique_primes"]} primes  {s["unique_faces"]} faces  {s["total_tokens"]:,} tokens')
        lines.append('─────────────────────────────────────────')
        return '\n'.join(lines)

    def process_parallel(self, cmd: str) -> str:
        """
        ~ parallel <path1> | <path2>  — align two parallel texts
        """
        parts = [p.strip() for p in cmd.split('|')]
        if len(parts) < 2:
            return 'Usage: ~ parallel <path1> | <path2> [| <path3> ...]'

        missing = [p for p in parts if not os.path.exists(p)]
        if missing:
            return f'Not found: {missing}'

        lines = ['── Parallel alignment ────────────────────']
        for p in parts:
            lines.append(f'  {os.path.basename(p)}')
        lines.append('')

        result = self.corpus.process_parallel(parts, verbose=False)
        lines.append(f'Words aligned: {result.get("words", 0):,}')
        lines.append(f'Time:          {result.get("time_s", 0):.2f}s')
        self.lexicon.save()
        s = self.lexicon.stats()
        lines.append(f'Lexicon now:   {s["unique_primes"]} primes  {s["unique_faces"]} faces')
        lines.append('─────────────────────────────────────────')
        return '\n'.join(lines)

    def _record(self, gamma: float, surface: str,
                domain: str = None) -> None:
        """Record that this surface form maps to this Riemann zero."""
        self.lexicon.record(gamma, surface, domain=domain)

    def _format(self, word) -> str:
        idx   = self._zero_index(word.gamma)
        known = self._lexicon.get(word.gamma, [word.surface])

        lines = [
            f'── ValaQuenta ──────────────────────',
            f'Surface:  {word.surface!r}',
            f'Prime:    σ = 0.5  γ = {word.gamma:.6f}  (ζ zero #{idx+1})',
            f'Energy:   E = {word.magnitude:.4f}  (xp — conserved)',
            f'Noether:  J⁺ = {word.noether_forward:.4f}  (what it IS)',
            f'          J⁻ = {word.noether_backward:.4f}  (what it cannot be)',
            f'DC:       {word.dc:.6f}  (the prime — Knowledge+Experience)',
        ]

        sigma = word.projections.get('sigma', None)
        if sigma is not None:
            lines.append(f'Forced σ: {sigma:.6f}  (derived from opposite sides — never assigned)')

        if word.domain:
            instruments = word.domain.instruments(RIEMANN_ZEROS)
            lines.append(f'Domain:   {word.domain.description!r}')
            lines.append(
                f'          γ∈[{word.domain.gamma_min:.3f}, {word.domain.gamma_max:.3f}]'
                f'  {len(instruments)} instruments'
                f'  T_H={word.domain.hawking_temperature():.4f}'
            )
        else:
            lines.append(f'Domain:   none  ({len(RIEMANN_ZEROS)} instruments available)')

        domain_desc = self._domain.description if self._domain else None
        known = self.lexicon.faces(word.gamma, domain=domain_desc, n=5)
        if known:
            faces_str = ', '.join(f'{s!r}({c})' for s, c in known)
            lines.append(f'Faces:    {faces_str}')
        else:
            lines.append(f'Faces:    building... (process a corpus: ~ corpus <path>)')

        lines.append('─────────────────────────────────────────')
        return '\n'.join(lines)

    def _zero_index(self, gamma: float) -> int:
        return min(range(len(RIEMANN_ZEROS)), key=lambda i: abs(RIEMANN_ZEROS[i] - gamma))
