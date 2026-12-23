import torch

print("=== PyTorch CUDA Check ===")
# CUDA 사용 가능 여부 (True / False)
is_available = torch.cuda.is_available()
print(f"CUDA 사용 가능 여부: {is_available}")

if is_available:
    # 사용 가능한 GPU 개수
    device_count = torch.cuda.device_count()
    print(f"사용 가능한 GPU 개수: {device_count}")
    
    # 현재 선택된 GPU 인덱스 / 이름
    current_device = torch.cuda.current_device()
    print(f"현재 GPU 인덱스: {current_device}")
    print(f"현재 GPU 이름: {torch.cuda.get_device_name(current_device)}")
    
    # PyTorch에 빌드된 CUDA 및 cuDNN 버전
    print(f"PyTorch CUDA 버전: {torch.version.cuda}")
    print(f"cuDNN 버전: {torch.backends.cudnn.version()}")
    
    # 실제 tensor 연산 테스트
    x = torch.tensor([1.0, 2.0, 3.0]).to("cuda")
    print(f"GPU 텐서 할당 테스트 성공: {x.device}")
else:
    print("GPU를 찾을 수 없습니다. CPU 모드로 동작합니다.")