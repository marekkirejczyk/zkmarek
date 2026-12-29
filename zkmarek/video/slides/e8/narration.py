"""Voice script of episode 8. The single source of truth for what is said.

Record each line as data/sound/e8/<id>.mp3. Until then the slides use an estimated duration.
Print a recording sheet with `script/narration`.

Status figures come from https://github.com/marekkirejczyk/howbadisit, last checked on
2026-12-28, and describe the state of the world in January 2027.
"""
from zkmarek.video.slides.common.narrated_slide import Line, Narration

JOINT_STATEMENT = "https://www.anthropic.com/news/joint-statement-cryptography"
AGENCIES_STATEMENT = (
    "https://www.cisa.gov/news-events/news/"
    "joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities"
)
VALSORDA = "https://words.filippo.io/nsa-advisory/"
AI_WEAKNESSES = "https://www.anthropic.com/research/discovering-cryptographic-weaknesses"
SHA_45_STEPS = "https://eprint.iacr.org/2026/3586"
LATTICE_IS_SAFE = "https://blog.cloudflare.com/pq-is-still-safe/"
AES_BICLIQUE = "https://eprint.iacr.org/2011/449"
NIST_CALL = "https://csrc.nist.gov/News/2016/Public-Key-Post-Quantum-Cryptographic-Algorithms"
FIPS_203 = "https://csrc.nist.gov/pubs/fips/203/final"
FIPS_205 = "https://csrc.nist.gov/pubs/fips/205/final"
NIST_TRANSITION = "https://csrc.nist.gov/pubs/ir/8547/final"
RADAR = "https://blog.cloudflare.com/radar-2026-year-in-review/"
UK_STUDY = "https://arxiv.org/abs/2608.02147"
PQ_DOMAIN = "https://blog.cloudflare.com/pq-your-domain/"
ML_DSA_SIZE = "https://blog.cloudflare.com/ml-dsa-will-have-to-do/"
LETS_ENCRYPT = "https://letsencrypt.org/2026/12/03/crypto-algorithms"
CHROME_POLICY = "https://googlechrome.github.io/chromerootprogram/cqrp/policy"
GOOGLE_ECC = "https://arxiv.org/abs/2603.28846"
BTC_COUNTS = "https://delvingbitcoin.org/t/unmigrated-coins-getting-the-data-on-the-table/3834"
BTC_CENSUS = (
    "https://delvingbitcoin.org/t/"
    "how-much-btc-sits-behind-keys-or-scripts-already-on-chain-block-975-019/3088"
)
BTC_STATEMENT = (
    "https://delvingbitcoin.org/t/joint-statement-on-post-quantum-signature-prioritization/3166"
)
BIP_341 = "https://bips.dev/341/"
BIP_361 = "https://bips.dev/361/"
CHAINCODE = "https://chaincode.com/bitcoin-post-quantum.pdf"
ETH_FAQ = "https://pq.ethereum.org/faq/"
ETH_PLAN = "https://pq.ethereum.org/plan/"
ETH_UPDATES = "https://pq.ethereum.org/updates/"
ETH_WAR_MODE = "https://blog.ethereum.org/2026/12/08/pqai-2"
ETH_KECCAK = "https://blog.ethereum.org/2026/11/24/pqai-1"
EIP_8479 = "https://pq.ethereum.org/briefs/eip8479/"
EIP_7607 = "https://eips.ethereum.org/EIPS/eip-7607"
BN254_WARNING = "https://blog.ethereum.org/2026/12/06/bn254-security-warning"

LINES = {
    # 1. The news
    "news-1": Line(
        "In December 2026, the headlines said that AI broke cryptography. "
        "So is your bank account safe? Are your bitcoins? Let's find out how bad it really is."
    ),
    "news-2": Line(
        "Here is what we know. Anthropic and OpenAI said that their researchers had separately found "
        "weaknesses in some of the cryptography that protects the internet. "
        "They told the US government. They did not say which algorithms, and they did not publish the methods.",
        (JOINT_STATEMENT, AGENCIES_STATEMENT),
    ),
    "news-3": Line(
        "Meanwhile, a new paper seems to land every day. A faster attack on seven rounds of AES. "
        "A kind of collision on forty-five steps of SHA-256. A quantum attack on lattices. It sounds like everything is falling.",
        (AI_WEAKNESSES, SHA_45_STEPS, LATTICE_IS_SAFE),
    ),
    "news-4": Line(
        "But look closer. Real AES has at least ten rounds, not seven. Real SHA-256 has sixty-four steps, not forty-five. "
        "Weakened versions, not the ones that protect you. And that quantum attack needs billions of perfect qubits. "
        "Cryptographers call that galactic: correct on paper, useless on this planet.",
        (AI_WEAKNESSES, SHA_45_STEPS, LATTICE_IS_SAFE),
    ),
    "news-5": Line(
        "So there are many breakthroughs, but one real problem. To see which one, we need to start with the basics."
    ),
    # 2. The basics
    "basics-1": Line(
        "Cryptography does three jobs for you. "
        "First, it lets two strangers agree on a secret key. Second, it proves who you are, with a signature. "
        "Third, it scrambles data, and it makes fingerprints of data, called hashes."
    ),
    "basics-2": Line(
        "The third job is done by brute mess. Ciphers and hashes stir the bits, round after round, "
        "until no pattern is left. There is very little structure for a clever mathematician, or a clever AI, to grab."
    ),
    "basics-3": Line(
        "The first two jobs are different. They need a puzzle that is easy in one direction and hard in the other. "
        "Today that puzzle is mostly elliptic curves. We spent the whole first season on them."
    ),
    "basics-4": Line(
        "Puzzles like that need beautiful structure. And structure is exactly where a breakthrough can hide. "
        "Going from the private key to the public key is easy. Going back should take longer than the age of the universe. "
        "But nobody has ever proved that there is no shortcut."
    ),
    "basics-5": Line(
        "That is the one problem. Many experts now suspect that common elliptic curves are weaker than we thought. "
        "It is an educated guess from the wording of government advice, not a published result. "
        "But it is serious enough that everybody started to move.",
        (VALSORDA,),
    ),
    # 3. Two kinds of risk
    "risks-1": Line(
        "To cut through the noise, let's ask two separate questions. "
        "The first is theoretical: do we know a safe algorithm at all? "
        "The second is operational: how far are we from actually using it?"
    ),
    "risks-2": Line(
        "Think of a bridge. Theoretical risk is: do engineers know how to build a bridge that stands? "
        "Operational risk is: great, but how do you replace this one while a million cars drive over it?"
    ),
    "risks-3": Line(
        "Operational risk is hard work, but we can plan it. Theoretical risk is nastier. "
        "We simply do not know what breakthrough we will see next month."
    ),
    # 4. Plan B
    "planb-1": Line(
        "Now the good news. We have a plan B, and we have it almost by accident."
    ),
    "planb-2": Line(
        "For decades we have known that a big quantum computer would break elliptic curves. "
        "So in 2016 the American standards institute, NIST, asked the world for replacements. "
        "Cryptographers spent eight years attacking each other's designs. The first standards came out in 2024.",
        (NIST_CALL, FIPS_203, FIPS_205, GOOGLE_ECC),
    ),
    "planb-3": Line(
        "The quantum computer has not arrived. AI came first. But the replacements do not use elliptic curves at all. "
        "They stand on different maths. So the umbrella we built for one storm works in another."
    ),
    "planb-4": Line(
        "There are two main families. Lattices are compact and fast, but the maths is younger, and it still has structure. "
        "Hash-based signatures are big and clumsy, but all they need is a good hash function. No fancy maths to break."
    ),
    "planb-5": Line(
        "And the two AI companies say that the weaknesses they found do not affect the new NIST standards. "
        "Imagine this news without a plan B. That would be a real catastrophe.",
        (JOINT_STATEMENT,),
    ),
    # 5. TLS
    "tls-1": Line(
        "So where are we in January 2027? Let's start with the one you use the most. "
        "You open your bank's website, and you see a padlock. That is TLS, and it does three things."
    ),
    "tls-2": Line(
        "It agrees on a secret key. It checks that the bank is really the bank. And then it encrypts everything you send."
    ),
    "tls-3": Line(
        "Start with encryption. That is AES and its friends, the messy kind. There is nothing to replace. Done.",
        (NIST_TRANSITION, AES_BICLIQUE),
    ),
    "tls-4": Line(
        "Next, the secret key. This was the most urgent part, because somebody can record your traffic today, "
        "and decrypt it years later, once the maths is broken. It is called harvest now, decrypt later."
    ),
    "tls-5": Line(
        "And here we were lucky, because the migration started early. At Cloudflare, one of the largest networks, "
        "73 percent of connections made by people already use a post-quantum key exchange. "
        "Most of you did it without noticing. Your browser updated itself.",
        (RADAR,),
    ),
    "tls-6": Line(
        "It is also a hybrid: the old lock and the new lock, both on the same door. An attacker has to break both. "
        "It is not everywhere, though. In a British study, only 44 percent of web services supported it.",
        (RADAR, UK_STUDY),
    ),
    "tls-7": Line(
        "The last part is proving that the bank is the bank. That is a signature in a certificate, "
        "and here the migration is at zero. No browser trusts a post-quantum certificate yet.",
        (PQ_DOMAIN,),
    ),
    "tls-8": Line(
        "Why? Size. Today's signature takes 64 bytes. The post-quantum one takes over two thousand, "
        "and every connection needs several of them. So the web is changing the whole format of certificates. "
        "The first ones are planned for early 2027.",
        (ML_DSA_SIZE, LETS_ENCRYPT, CHROME_POLICY),
    ),
    "tls-9": Line(
        "At least a signature cannot be attacked backwards in time. Forging one tomorrow does not help you impersonate the bank yesterday. "
        "So TLS is in a fairly good place. And it has a superpower: a handful of companies can update most of the world."
    ),
    # 6. Bitcoin
    "bitcoin-1": Line(
        "Bitcoin does not have that superpower. But it has another advantage. It is simple."
    ),
    "bitcoin-2": Line(
        "Bitcoin uses hashes for mining and for linking blocks. Those are fine. Nothing to migrate. "
        "Only one thing has to change: the signature that lets you spend your coins.",
        (GOOGLE_ECC, CHAINCODE),
    ),
    "bitcoin-3": Line(
        "So which coins are in danger? To forge your signature, an attacker needs your public key. "
        "And a typical Bitcoin address is not your public key. It is a hash of it."
    ),
    "bitcoin-4": Line(
        "As long as you only receive coins, the world sees just the hash. The hash is a shield. "
        "But when you spend, you have to show the public key. From that moment the shield is gone, "
        "and anything left on that address is exposed.",
        (BIP_341,),
    ),
    "bitcoin-5": Line(
        "Two warnings. Some addresses never had the shield: the very old ones, and the newest type, Taproot. "
        "And the shield always drops for a few minutes while your payment waits for a block. "
        "So it buys time. It is not a fix.",
        (BIP_341, GOOGLE_ECC),
    ),
    "bitcoin-6": Line(
        "At the end of December 2026, around five and a half million bitcoins sat behind keys that are already public. "
        "That is less than a month earlier, because people started to move them. "
        "But about 1.7 million are very old coins, and many of their owners are probably gone.",
        (BTC_COUNTS, BTC_CENSUS, BIP_361),
    ),
    "bitcoin-7": Line(
        "So technically, Bitcoin is the easier one. The hard part is people. "
        "Nobody is in charge, and Bitcoin has never moved everyone to new cryptography. "
        "Its last big upgrades took years: about six for SegWit to be widely used, and more than seven for Taproot, from idea to activation.",
        (CHAINCODE,),
    ),
    "bitcoin-8": Line(
        "In January 2027 there is no post-quantum signature in Bitcoin. "
        "But nine well-known developers called it their top priority, and they promised draft proposals by the end of the month. "
        "The hottest question has no answer yet: what to do with the coins that never move?",
        (BTC_STATEMENT, BTC_COUNTS),
    ),
    # 7. Ethereum
    "ethereum-1": Line(
        "Ethereum is the mirror image. It is used to big upgrades. In 2025 alone it shipped two. "
        "But it has not one thing to replace. It has four.",
        (EIP_7607,),
    ),
    "ethereum-2": Line(
        "Number one: accounts. The same signature problem as in Bitcoin, and the same shield. "
        "An Ethereum address is a hash of the public key. If an account has never sent a transaction, its key is still hidden.",
        (ETH_FAQ,),
    ),
    "ethereum-3": Line(
        "But there is a twist. In Bitcoin you can use a fresh address every time. "
        "In Ethereum you live in one account for years. One transaction, even a tiny one, and the key is public forever. "
        "Even signing in to an app with your wallet can reveal it.",
        (ETH_FAQ,),
    ),
    "ethereum-4": Line(
        "Number two: validators. They sign every block, with a special signature that lets thousands of votes be squeezed into one. "
        "The hash-based replacement cannot do that easily. So the current plan is to have fewer validators vote at a time.",
        (ETH_UPDATES, ETH_PLAN),
    ),
    "ethereum-5": Line(
        "Number three: blobs, the data of layer twos. They are sealed with KZG commitments, from episodes four and five. "
        "Remember toxic waste? Whoever solves the curve puzzle once, gets it back, and can cheat forever. "
        "The replacement is still an early draft.",
        (GOOGLE_ECC, EIP_8479),
    ),
    "ethereum-6": Line(
        "Number four: zero-knowledge proofs, used by rollups, bridges and privacy apps. "
        "Many of them use a curve called BN254, and here the warning is loud. "
        "The Ethereum Foundation says to treat it as insecure, even against ordinary computers. Each app has to migrate on its own.",
        (BN254_WARNING,),
    ),
    "ethereum-7": Line(
        "Four problems, but one direction: replace curves with hashes. Ethereum's own hash function, Keccak, stays as it is.",
        (ETH_KECCAK, ETH_FAQ),
    ),
    "ethereum-8": Line(
        "The foundation calls it war mode. Test networks are running, and the target is the first half of 2027. "
        "But it is a target. None of these upgrades has a date yet.",
        (ETH_WAR_MODE, ETH_FAQ, ETH_PLAN),
    ),
    # 8. Scoreboard
    "score-1": Line(
        "Let's put it all on one board. This is the status for January 2027. "
        "The left light is operational risk. The right light is theoretical risk.",
        ("https://howbadisit-marekkirejczyks-projects.vercel.app",),
    ),
    "score-2": Line(
        "TLS is mostly green. Bitcoin has one yellow light, but a stubborn one. "
        "Ethereum has the most yellow, but it is also moving fast."
    ),
    "score-3": Line(
        "And notice what is missing. There is no red. "
        "For every single thing on this board, we know what to replace it with. "
        "Yellow means: we have never done it before, or we are not sure it will last."
    ),
    # 9. Myths
    "myths-1": Line("Now let's kill some myths."),
    "myths-2": Line(
        "Myth one: AI broke all cryptography. No. The suspicion is about one family of puzzles. "
        "Full AES and full SHA-256 are standing.",
        (JOINT_STATEMENT, VALSORDA, NIST_TRANSITION),
    ),
    "myths-3": Line(
        "Myth two: we are safe until quantum computers arrive. "
        "We can't count on that any more. Better maths may be enough, on an ordinary computer.",
        (PQ_DOMAIN, BN254_WARNING),
    ),
    "myths-4": Line(
        "Myth three: post-quantum cryptography needs a quantum computer. "
        "It runs on the phone in your pocket. It is probably running there right now.",
        (RADAR,),
    ),
    "myths-5": Line(
        "Myth four: a quantum computer will take over Bitcoin mining. "
        "No. It would be hundreds of times slower than one ordinary mining machine.",
        (GOOGLE_ECC,),
    ),
    "myths-6": Line(
        "Myth five: I never spent from my address, so I am safe forever. "
        "You are safer, not safe. The shield falls when you spend."
    ),
    "myths-7": Line(
        "And myth six: I have to act tonight. Please don't. "
        "Panic is when people type their seed phrase into a fake quantum rescue website."
    ),
    # 10. What happens next
    "future-1": Line(
        "So what happens next? Honestly, nobody knows. But I think that in half a year we will know much more. "
        "Watch one thing: do the breakthroughs keep coming, month after month?"
    ),
    "future-2": Line(
        "If they do, we have to be more radical, and go to places where the maths is not the issue. "
        "Signatures made only of hashes. Or even no key exchange at all."
    ),
    "future-3": Line(
        "Today your phone and your bank create a fresh secret on the fly, with Diffie-Hellman. "
        "Instead, the bank could give you a secret key up front, for example inside your card. "
        "It is less convenient. But there is no puzzle left to solve."
    ),
    "future-4": Line(
        "If the breakthroughs slow down, things look much brighter. "
        "The new algorithms survive, we finish the migration, and we get a stable foundation again."
    ),
    "future-5": Line(
        "And one thing is almost certain. Cryptography will move much faster, like everything that AI touches. "
        "The same tools that find attacks can also design and test new algorithms."
    ),
    "future-6": Line(
        "They can write the code too. And they can help with formal verification: "
        "a mathematical proof, checked by a machine, that the code does exactly what the design says. "
        "It used to be slow and expensive. If it becomes cheap, we can replace cryptography quickly and still trust the code."
    ),
    # 11. Summary
    "summary-1": Line(
        "So, how bad is it really? One family of puzzles is in trouble. We have replacements, because people prepared for years."
    ),
    "summary-2": Line(
        "The web is well on its way. Bitcoin has one thing to change, and has to agree on it. "
        "Ethereum has four, and is racing."
    ),
    "summary-3": Line(
        "What can you do? Update your browser, your phone and your wallet. "
        "Don't keep your savings on an address you have already spent from. And never share your seed phrase."
    ),
    "summary-4": Line(
        "The ball is still in play. But the likely ending is less dramatic than the headlines. "
        "Cryptography is not dead. It is about to move faster than ever."
    ),
}

NARRATION = Narration(sound_directory="data/sound/e8", lines=LINES)
