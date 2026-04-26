import torch

def main():
    print("Hello from 01-building-llm!")
    print("Torch_version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())


if __name__ == "__main__":
    main()
