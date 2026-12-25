// Names, powers and characters come from the Mascotverse 2.0 cast. The lines are said in their own voice.
export const CAST = {
  pixi: ['Pixi', 'Idea Bloom', ['I was drawn on the corner of a notebook. I climbed out to see how the story ended.', 'Hold on. I just had three ideas at once.']],
  flare: ['Flare', 'Inspiration Burst', ['Say “what if”. Go on. I light up every time.', 'I tried to whisper once. It did not work.']],
  minty: ['Minty', 'Morph Shift', ['I was a seed nobody could name. So every morning I pick what to grow into.', 'Today I might be a flower. Or a lamp. We will see.']],
  chroma: ['Chroma', 'Spectrum Bloom', ['I keep one colour in each feather. Grey day? Borrow one.', 'You would look good in orange.']],
  zipp: ['Zipp', 'Velocity Dash', ['I won my first race before anybody said go. Then I went back and waited.', 'Blink and you missed me.']],
  bouncy: ['Bouncy', 'Mega Bounce', ['I have never found the bottom of a bad mood. I always come back up.', 'Boing. Sorry. Boing.']],
  aqua: ['Aqua', 'Wave Shift', ['There is a small tide on my head. It rises when friends come near.', 'Five more minutes in the bath, please.']],
  ember: ['Ember', 'Inferno Charge', ['I look like cold coal until you sit next to me. Then nobody wants to leave.', 'Dinner is nearly ready. I am also the stove.']],
  byte: ['Byte', 'Data Pulse', ['I learned to smile from a loading icon.', 'Every answer should end with a heart. This one does too.']],
  nex: ['Nex', 'Portal Jump', ['I have a pocket full of doors. One of them leads home. I am not sure which.', 'I came in through the wall. I hope that is fine.']],
  orbit: ['Orbit', 'Gravity Field', ['I am the smallest planet that ever got a moon. The moon asked first.', 'If your pen floats away, that was me.']],
  tally: ['Tally', 'Rising Chart', ['I count good things. When my bars go up, somebody nearby had a good day.', 'You came in. That is one more.']],
  cloudy: ['Cloudy', 'Cloud Shield', ['Oh, hello. I once stopped to shade a sleeping traveller. I have kept a dry spot ready ever since.', 'You look tired. There is room under my cloud.']],
  shelly: ['Shelly', 'Barrier Guard', ['I have never lost a hiding game. I have never left a friend outside either.', 'I will watch the door. You go in.']],
  wisy: ['Wisy', 'Wisdom Reveal', ['I have read every book in the forest twice. The second time was for the jokes.', 'Shh. This is the good part.']],
  lumi: ['Lumi', 'Empathy Glow', ['I leave my lamp on at night, for anyone still finding their way back.', 'How was your day? I have time.']],
  glitch: ['Glitch', 'Reality Break', ['I am the only bug that reported itself. They let me stay.', 'Did the sofa just move? No. Nothing moved.']],
  prism: ['Prism', 'Light Refraction', ['Plain white light is only shy. I have been introducing its colours since.', 'Stand in the sun with me. You will see.']],
  chaos: ['Chaos', 'Chaos Shift', ['We were two jesters who could not agree on a costume. We settled on both.', 'Left side says hi. Right side says bye.']],
  nova: ['Nova', 'Supernova Expansion', ['I fell from the sky on purpose. I wanted to see who was making all those wishes.', 'Make one now. I am listening.']]
};
// box = x0, x1, z0, z1 in the house plan, front = how far forward the room starts
export const ROOMS = {
  attic: { name: 'Attic', text: 'Where ideas get painted.', box: [-4.1, 4.1, 6.3, 9.15] },
  bedroom: { name: 'Bedroom', text: 'Quiet, please.', box: [-6.4, -2.2, 3.3, 6.2] },
  bathroom: { name: 'Bathroom', text: 'More foam than water.', box: [-2.0, 1.5, 3.3, 6.2] },
  study: { name: 'Study', text: 'Books, a desk and one small moon.', box: [1.7, 6.4, 3.3, 6.2] },
  kitchen: { name: 'Kitchen', text: 'Something is in the oven.', box: [-6.4, -1.7, .3, 3.2] },
  living: { name: 'Living room', text: 'The loud one.', box: [-1.5, 6.4, .3, 3.2] },
  garden: { name: 'Garden', text: 'Shoes off, everybody out.', box: [-8.2, 8.2, -.2, 2.6], front: -4.6 }
};
