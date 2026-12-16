
import unittest
from unittest.mock import patch
from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_emotion_detector(self, mock_post):

        cases = [
            ("I am glad this happened", "joy"),
            ("I am really mad about this", "anger"),
            ("I feel disgusted just hearing about this", "disgust"),
            ("I am so sad about this", "sadness"),
            ("I am really afraid that this will happen", "fear")
        ]

        for text, expected in cases:
            with self.subTest(emotion=expected):

                scores = {
                    "anger": 0.025,
                    "disgust": 0.025,
                    "fear": 0.025,
                    "joy": 0.025,
                    "sadness": 0.025
                }

                scores[expected] = 0.90

                mock_post.return_value.status_code = 200
                mock_post.return_value.json.return_value = {
                    "emotionPredictions": [
                        {"emotion": scores}
                    ]
                }

                result = emotion_detector(text)

                self.assertEqual(
                    result["dominant_emotion"],
                    expected
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
