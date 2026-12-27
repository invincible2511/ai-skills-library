/** Written by tools/build_docs.py, together with ../docs. */
import sidebar from './sidebar.json' with { type: 'json' };

/** What is special about this site. Everything else in web/ is shared, apart from src/home/. */
export default {
	name: 'AI Skills Library',
	repo: 'invincible2511/ai-skills-library',
	base: '/ai-skills-library',
	description: 'Free, ready-to-use AI skills for everyday work, as Agent Skills for Claude and copy-paste prompts for any assistant.',
	/** Where version numbers come from: 'release' asks GitHub, 'changelog' reads CHANGELOG.md, null shows none. */
	version: 'changelog',
	/** The pages are made from skills/ and curated/, so there is no single file to edit. */
	edit: false,
	nav: [
		{ label: 'Pick your skills', to: 'pick/' },
		{ label: 'How to use', to: 'how-to-use/' },
		{ label: 'Curated', to: 'curated/' },
		{ label: 'Contribute', to: 'contributing/' },
	],
	sidebar,
};
